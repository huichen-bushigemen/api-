from monitor_agent import ChangeMonitorAgent
from analysis_agent import AnalysisAgent
from doc_agent import DocAgent

def run_workflow():
    print("--- Starting OpenClaw Sync Workflow ---")
    
    # 1. Monitor
    monitor = ChangeMonitorAgent()
    changes = monitor.watch_git()
    
    # 2. Analyze
    analyzer = AnalysisAgent()
    for file in changes:
        api_info = analyzer.analyze_code(file)
        
        # 3. Doc Update
        doc_agent = DocAgent()
        doc_agent.update_docs(api_info)
        
    print("--- Workflow Completed Successfully ---")

if __name__ == "__main__":
    run_workflow()
