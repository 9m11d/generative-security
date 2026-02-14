**Labs Notebook Week 6**

---

[[_TOC_]]

## 06.1 Code Generation
### 1. Code Generation
Prompt Generation:

![](../assets/screenshots/labs6/cg1.png)
![](../assets/screenshots/labs6/cg2.png)
![](../assets/screenshots/labs6/cg3.png)
![](../assets/screenshots/labs6/cg4.png)

Code output:

![](../assets/screenshots/labs6/cg5.png)

From the above, we can see that the generated code was essentially exactly the same as the provided module. This clearly happened as the LLM that generated the prompt took a highly detailed approach, leaving nothing to interpetation. This reulted in a prompt that exactly spelled out the code to generate with natural language (down to names of objects, arguments, etc). 

Note: I moved to Gemini 3's chat application after this section, as ChatGPT's web app was having weirdly formatted output.

### 2. Unittest Generation
Code output:

![](../assets/screenshots/labs6/tests1.png)
![](../assets/screenshots/labs6/tests2.png)

Test Results:

![](../assets/screenshots/labs6/tests3.png)

### 3. Type Annotation
Annotated Code Output (for one of the functions):

![](../assets/screenshots/labs6/annotate1.png)

Execution Results: since the provided users-password authentication module is just a class with nothing to execute (and therefore so is the generated annotated version), I was not 100% sure how to interpret "take a screenshot of the successful execution of the generated code". To best show successful execution of the generated annotated version, I appended a main function that runs exactly:

```python
u = Users()
print("Admin correct password:", u.checkUser("admin", "password123"))
print("Admin wrong password:", u.checkUser("admin", "wrong"))
print("Add alice:", u.addUser("alice", "secret"))
print("Check alice:", u.checkUser("alice", "secret"))
```

This way, I could show successful output in the screenshot.

![](../assets/screenshots/labs6/annotate1.png)

### 4. Code Modification

