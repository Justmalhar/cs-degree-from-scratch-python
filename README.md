# CS Degree From Scratch — Python

_Learn everything from Computer Science degree as hands-on Python projects._

This repo is the **index** for a family of GitHub repositories that teach B.E./B.Sc./M.S.-level Computer Science by **building real systems from scratch in Python**:

- Algorithms, data structures  
- Compilers and interpreters  
- Operating system simulators and shells  
- Databases and Redis-style key–value stores  
- Git, Docker-like containers, CI  
- Web servers, frameworks, and small SaaS apps  
- Networking, security, cryptography  
- Machine learning and neural networks  

Each topic lives in its **own repo**, and this repo ties them together into a **“CS degree as projects”** roadmap.

---

## 1. Goals

- Teach CS concepts through **implementation**, not memorization.  
- Use **Python** everywhere so learners can focus on ideas.  
- Cover the **core subjects of a B.E./B.Sc. in CS** and a good chunk of an M.S.  
- Make each sub-repo self-contained: code, tests, docs, exercises.

This is **not** a crash course. It’s a **multi-year curriculum** you can follow at your own pace.

---

## 2. How This Project Is Organized

- This repo:  
  - Curriculum map  
  - Index of project repos  
  - Suggested learning paths

- Child repos (examples):  
  - `algorithms-from-scratch-python`  
  - `database-from-scratch-python`  
  - `programming-language-from-scratch-python`  
  - `redis-clone-python`  
  - `git-from-scratch-python`  
  - `os-simulator-python`  
  - `shell-from-scratch-python`  
  - `webserver-from-scratch-python`  
  - `ml-from-scratch-python`  
  - …

All child repos are under the same account:

```text
https://www.github.com/justmalhar/{repo_name}
```

For example:

- Algorithms:  
  `https://www.github.com/justmalhar/algorithms-from-scratch-python`
- Database:  
  `https://www.github.com/justmalhar/database-from-scratch-python`

---

## 3. What You’ll Build (Project Index)

### 3.1 Core Programming, DS & Algorithms

| Project | What you build | Repo |
|--------|-----------------|------|
| **Algorithms From Scratch** | Sorting, searching, graph algorithms, DP, greedy routines with time/space analysis. | [`algorithms-from-scratch-python`](https://www.github.com/justmalhar/algorithms-from-scratch-python) |
| **Data Structures Visualizer** | Library + simple UI to visualize arrays, lists, trees, heaps, graphs step-by-step. | [`data-structures-visualizer-python`](https://www.github.com/justmalhar/data-structures-visualizer-python) |

---

### 3.2 Theory: Automata, Formal Languages, Graphs

| Project | What you build | Repo |
|--------|-----------------|------|
| **Automata Simulator** | Regex → NFA → DFA converter, DFA/NFA/PDA simulators, acceptance tests. | [`automata-simulator-python`](https://www.github.com/justmalhar/automata-simulator-python) |
| **Graph Theory Labs** | Graph library + algorithms: BFS/DFS, SCC, shortest paths, MST, flows (toy). | [`graph-theory-labs-python`](https://www.github.com/justmalhar/graph-theory-labs-python) |

---

### 3.3 Operating Systems & Shells

| Project | What you build | Repo |
|--------|-----------------|------|
| **OS Simulator** | Process scheduler (FCFS, SJF, RR), virtual memory and paging simulator, simple file system on a single file. | [`os-simulator-python`](https://www.github.com/justmalhar/os-simulator-python) |
| **Shell From Scratch** | Unix-style shell with built-ins (`cd`, `pwd`), running external programs, pipes and redirection. | [`shell-from-scratch-python`](https://www.github.com/justmalhar/shell-from-scratch-python) |

---

### 3.4 Networking & Web Servers

| Project | What you build | Repo |
|--------|-----------------|------|
| **Network Stack Labs** | TCP/UDP socket tools, reliable transport over UDP, simple chat and file transfer. | [`network-stack-python`](https://www.github.com/justmalhar/network-stack-python) |
| **HTTP Web Server** | Minimal HTTP/1.1 server: routing, static files, tiny template engine, optional `asyncio` version. | [`webserver-from-scratch-python`](https://www.github.com/justmalhar/webserver-from-scratch-python) |

---

### 3.5 Databases & Storage

| Project | What you build | Repo |
|--------|-----------------|------|
| **Toy SQL Database** | SQLite-like engine: on-disk pages, B+-tree index, subset of SQL (`CREATE`, `INSERT`, `SELECT`, `WHERE`). | [`database-from-scratch-python`](https://www.github.com/justmalhar/database-from-scratch-python) |
| **Redis-Style Key–Value Store** | In-memory store with strings/lists/sets, snapshot or append-only persistence, basic pub/sub. | [`redis-clone-python`](https://www.github.com/justmalhar/redis-clone-python) |

---

### 3.6 Programming Languages & VMs

| Project | What you build | Repo |
|--------|-----------------|------|
| **Tiny Programming Language** | Lexer, parser, AST, evaluator or compiler for a small language with variables, functions, control flow. | [`programming-language-from-scratch-python`](https://www.github.com/justmalhar/programming-language-from-scratch-python) |
| **Bytecode VM** | Stack-based virtual machine, bytecode format, instructions (`LOAD`, `STORE`, `ADD`, `JUMP`, `CALL`, `RET`). | [`bytecode-vm-from-scratch-python`](https://www.github.com/justmalhar/bytecode-vm-from-scratch-python) |

---

### 3.7 Software Engineering Tools

| Project | What you build | Repo |
|--------|-----------------|------|
| **Git From Scratch** | `.pygit` object store, blobs/trees/commits, `init`, `add`, `commit`, `log`, `status`. | [`git-from-scratch-python`](https://www.github.com/justmalhar/git-from-scratch-python) |
| **Docker-Lite** | Small container runner using OS primitives (where available): namespaces, cgroup-style limits (or simulated), rootfs isolation. | [`docker-lite-python`](https://www.github.com/justmalhar/docker-lite-python) |
| **CI Runner** | Minimal CI: run tests on each push (local), collect logs, simple status dashboard. | [`ci-runner-python`](https://www.github.com/justmalhar/ci-runner-python) |

---

### 3.8 Web Frameworks & Applications

| Project | What you build | Repo |
|--------|-----------------|------|
| **REST Framework** | Flask-like microframework: routing, middleware, request/response objects, JSON helpers. | [`rest-framework-from-scratch-python`](https://www.github.com/justmalhar/rest-framework-from-scratch-python) |
| **Simple SaaS App** | Multi-user CRUD app with auth, sessions/JWT, database backend, and HTML templates. | [`simple-saas-python`](https://www.github.com/justmalhar/simple-saas-python) |

---

### 3.9 AI, ML & Neural Networks

| Project | What you build | Repo |
|--------|-----------------|------|
| **ML From Scratch** | Numpy-based implementations of regression, classification, clustering, and training loops. | [`ml-from-scratch-python`](https://www.github.com/justmalhar/ml-from-scratch-python) |
| **Neural Net From Scratch** | Feedforward NN with backprop, training on MNIST or similar, no high-level frameworks. | [`neural-net-from-scratch-python`](https://www.github.com/justmalhar/neural-net-from-scratch-python) |

---

### 3.10 Security & Cryptography

| Project | What you build | Repo |
|--------|-----------------|------|
| **Crypto Labs** | Implement classic ciphers, toy block modes, hash constructions; compare with real libraries. | [`crypto-labs-python`](https://www.github.com/justmalhar/crypto-labs-python) |
| **Auth System** | Password hashing, session handling, CSRF tokens, basic best practices for web auth. | [`auth-system-from-scratch-python`](https://www.github.com/justmalhar/auth-system-from-scratch-python) |

---

### 3.11 Electives & Fun Projects

| Project | What you build | Repo |
|--------|-----------------|------|
| **Search Engine** | Crawler, inverted index, TF-IDF ranking, basic query interface. | [`search-engine-from-scratch-python`](https://www.github.com/justmalhar/search-engine-from-scratch-python) |
| **2D Game Engine Lite** | Simple engine using `pygame`: game loop, entities, collision handling. | [`game-engine-lite-python`](https://www.github.com/justmalhar/game-engine-lite-python) |

---

## 4. Mapping to a B.E. / B.Sc. CS Curriculum

A possible “degree-style” order (you can adjust):

### Year 1 — Programming & Foundations

1. `algorithms-from-scratch-python`  
2. `data-structures-visualizer-python`  
3. `graph-theory-labs-python`  

Parallel reading: discrete math, basic logic, intro CS texts.

---

### Year 2 — Systems, OS, Networks

4. `os-simulator-python`  
5. `shell-from-scratch-python`  
6. `network-stack-python`  
7. `webserver-from-scratch-python`  

This covers most **OS + Networks** coursework.

---

### Year 3 — Databases, PL, Software Engineering

8. `database-from-scratch-python`  
9. `redis-clone-python`  
10. `programming-language-from-scratch-python`  
11. `bytecode-vm-from-scratch-python`  
12. `git-from-scratch-python`  

This set hits **DBMS, compilers, and SE tools**.

---

### Year 4 — Advanced Systems, Web, AI, Security

13. `docker-lite-python`  
14. `rest-framework-from-scratch-python`  
15. `simple-saas-python`  
16. `ml-from-scratch-python`  
17. `neural-net-from-scratch-python`  
18. `crypto-labs-python`  
19. `auth-system-from-scratch-python`  

Electives like `search-engine-from-scratch-python` and `game-engine-lite-python` can be placed as capstones.

---

## 5. What Each Child Repo Contains

Every child repo follows a similar pattern:

- **`README.md`**
  - Concept overview  
  - Project roadmap (stages)  
  - How to run code and tests  
  - Exercises and extra challenges  

- **Code**
  - `src/` package with clear modules  
  - CLI or REPL where appropriate  
  - Minimal but readable structure

- **Tests**
  - `tests/` with `pytest`  
  - Tests for each stage so learners get tight feedback

- **Docs**
  - Short design notes: how the system is structured  
  - Links to further reading

- **Exercises**
  - Incremental tasks (Stage 0, Stage 1, …)  
  - Optional stretch goals

---

## 6. How to Use This Index

### Self-study

1. Pick a **track** (e.g., “Systems” or “Web & Databases”).  
2. Clone the relevant repo:  

   ```bash
   git clone https://www.github.com/justmalhar/algorithms-from-scratch-python
   cd algorithms-from-scratch-python
   pip install -r requirements.txt
   pytest
   ```

3. Follow the project’s README and exercises.  
4. Treat each project as a **course with a lab**.

### In a classroom

- Assign each repo as:
  - A semester-long lab, or  
  - A multi-week project  
- Use the tests as automatic grading seeds.  
- Ask students to extend or optimize the baseline implementation.

---

## 7. Contributing

Planned contribution guidelines (high-level):

- Keep everything **Python-first**.  
- Prefer **clear code** over micro-optimizations.  
- When adding a project:
  - Provide a short design doc (`docs/design.md`).  
  - Add tests.  
  - Add staged exercises in `exercises/`.  
- Propose new projects that **teach a core CS concept by building something non-trivial**.

(When this project is ready for outside contributors, a full `CONTRIBUTING.md` will be added.)

---

## 8. License

All code in this repo is released under the **MIT License**.

---

## 9. Status

This repo is the **index and plan** for:

- `cs-degree-from-scratch-python` (this repo)  
- Child repos listed above, hosted at:  

```text
https://www.github.com/justmalhar/{repo_name}
```

Repos will be created and filled out over time.  

Use this README as the central directory and curriculum map.
