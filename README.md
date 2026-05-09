# Tabletop Breach Simulator | Server-Authoritative State Engine

An interactive, node-based threat simulation engine designed to test Incident Response (IR) methodologies. Users navigate complex scenarios (Ransomware, Malicious Insiders, Cloud Leaks) where every decision actively impacts containment metrics and financial fallout.

## 🛡️ AppSec Architecture: Server-Authoritative Design

While typical text-based browser games store their decision trees (JSON) entirely in the frontend JavaScript, this project was built with a strict **Security First** mindset. 

* **Never Trust the Client:** The complete Directed Acyclic Graph (DAG) representing the scenarios exists purely in the backend memory. The frontend is treated as an untrusted client.
* **State Validation Engine:** When a user selects an action, the frontend must submit a POST request to `/api/action/{current_node}/{next_node}`. The FastAPI engine actively validates that the requested state transition is mathematically possible from the current node before serving the next narrative block. 
* **Anti-Tampering:** This architecture eliminates the ability for users to inspect the browser source code to find the "winning path" or forge API requests to manipulate their financial impact scores.

## 🚀 Execution

1. Clone the repository:
   ```bash
   git clone [https://github.com/BhaveshsinghRathod/Breach_Simulator.git](https://github.com/BhaveshsinghRathod/Breach_Simulator.git)
   cd Breach_Simulator