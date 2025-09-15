# Package Sorting Robot

A Python implementation of the `sort` function for Thoughtful’s robotic automation factory.  
The function sends packages to the correct stack (**STANDARD**, **SPECIAL**, or **REJECTED**) based on **volume**, **dimensions**, and **mass**.

---

## 📦 Problem Overview
The robotic arm must classify packages into three stacks:

| Stack      | Criteria                                                                                      |
|------------|------------------------------------------------------------------------------------------------|
| **STANDARD** | Package is **not bulky** and **not heavy**                                                   |
| **SPECIAL**  | Package is **bulky OR heavy** (but not both)                                                 |
| **REJECTED** | Package is **bulky AND heavy**                                                               |

### Definitions
* **Bulky**:  
  * Volume ≥ **1,000,000 cm³** (Width × Height × Length), **OR**
  * Any dimension ≥ **150 cm**
* **Heavy**:  
  * Mass ≥ **20 kg**

---

## 🛠️ Tech Stack
* **Python 3.8+**  
* Standard Library only (no external dependencies)

---

## 🚀 Installation
Clone the repository and navigate into it:
```bash
git clone https://github.com/<your-username>/Thoughtful-AI-Screen-sort-function.git
cd Thoughtful-AI-Screen-sort-function
run python -m unittest test_sort.py
