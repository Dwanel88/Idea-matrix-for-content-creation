from .config import Engine2Config
from .models import ReferenceReport
from .providers import ProviderRegistry
from .shot_matching import match_shots_to_references
class ReferenceMatchingPipeline:
    def __init__(self,config=None,registry=None):
        self.config=config or Engine2Config(); self.config.validate(); self.registry=registry or ProviderRegistry()
    def run(self,supplied=None,query=None,project_id=None,engine1_report=None):
        supplied=supplied or []; r=ReferenceReport(project_id=project_id,discovery_mode=self.config.discovery_mode)
        if self.config.discovery_mode!="discover_only": r.references.extend(supplied)
        discover=self.config.discovery_mode=="discover_only" or (self.config.discovery_mode=="hybrid" and (not supplied or self.config.discover_when_user_references_exist))
        if discover and query:
            remaining=self.config.max_discovered_references
            for p in self.registry.discovery_providers():
                if remaining<=0: break
                if self.config.enabled_providers and p.provider_id not in self.config.enabled_providers: continue
                if not p.is_available(): r.limitations.append("Discovery provider unavailable: "+p.provider_id); continue
                found=p.search(query,remaining)
                for item in found[:remaining]: item.source_type="discovered"; r.references.append(item)
                remaining-=len(found[:remaining])
        for a in self.registry.analyzers():
            for i,ref in enumerate(r.references):
                if a.capabilities and not (a.capabilities & {ref.media_type,"all"}): continue
                try: r.references[i]=a.analyze(ref)
                except Exception as e: r.limitations.append(f"Analyzer {a.analyzer_id} failed for {ref.reference_id}: {type(e).__name__}")
        if self.config.discovery_mode=="hybrid" and not query: r.limitations.append("No discovery query supplied; supplied references only.")
        report=r.to_dict()
        if engine1_report:
            report["matches"]=match_shots_to_references(engine1_report,report["references"],self.config.min_relevance_threshold)
            if not report["matches"]: report["limitations"].append("No shot-specific reference matches met the metadata similarity threshold; no visual similarity is implied.")
        else: report["limitations"].append("Engine 1 report not supplied; shot-specific reference matching was skipped.")
        return _ReportView(report)
class _ReportView:
    def __init__(self,data): self._data=data
    def to_dict(self): return self._data
