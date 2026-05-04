class DocAgent:
    def update_docs(self, api_info):
        print(f"[DocAgent] Updating API documentation for {api_info['api_name']}...")
        # Simulate updating markdown
        with open("API.md", "a") as f:
            f.write(f"\n## {api_info['api_name']}\nType: {api_info['type']}\n")
        return True

doc_agent = DocAgent()
doc_agent.update_docs({"api_name": "process_payment", "type": "POST"})
