# Lab Notebook 1: 
**Note:** I have made my ODINID visible on my shell prompt so that that can serve as my identifier for all such screenshots.

## Table of Contents

- [01.1 Setup](#011-setup)
- [01.2 Ollama](#012-ollama)
- [01.3 Programmatic Model Acess](#013-programmatic-model-access)
- [01.4 Model Testing](#014-model-testing)

## 01.1 Setup

- Using my PSU google cloud account, 
![](/home/qmild/src/school/cs-575/screenshots/Labs1/cloud-account-setup.png)
- I then created the Kali VM with `gcloud compute instances create kali-vm  --machine-type e2-medium --zone us-west1-b  --image-project pdx-cs  --image kali-rolling-latest`
![](/home/qmild/src/school/cs-575/screenshots/Labs1/kali-vm-setup.png)
- I prefer just using my usual terminal over the google cloud web-based access methods, so after adding my personal public key to the `~/.ssh/authorized_keys` file, I could ssh via the external IP addesss.
- I then installed the remote-desktop related packages as instructed and enabled the `xrdp` service unit.
![](/home/qmild/src/school/cs-575/screenshots/Labs1/xrdp-setup.png)
- I could now connect with `remmina`
![](/home/qmild/src/school/cs-575/screenshots/Labs1/remote-desktop-connected.png)
- I also created the google open API key and added the assoicated exports to my shell startup files. I skipped the openAI and anthropic setup as it requires adding a credit card and was listed as optional.
- I similarily setup LangChain, portswigger, SerpApi, etc as instructed.
- Finally, I setup the gitlab repo and added both the instructor and TA as developer.

## 01.2 Ollama

2. **How much GPU memory does the accelerator have?:** 16GB 
7. **Test Models:** I downloaded `gemma3`, `llama3`, and `llama3.1` for my test models. The below screenshots show the result of the PSU haiku prompt as well as the monitor running at the same time.
![](/home/qmild/src/school/cs-575/screenshots/Labs1/test-models-gemma3.png)
![](/home/qmild/src/school/cs-575/screenshots/Labs1/test-models-llama3.png)
![](/home/qmild/src/school/cs-575/screenshots/Labs1/test-models-llama3.1.png)

## 01.3 Programmatic Model Access

1. **Models via APIs:** For this section, my screenshot only includes the google output, as I did not sign-up for the needed accounts for the optional (credit card required) models.
![](/home/qmild/src/school/cs-575/screenshots/Labs1/models-via-api.png)
2. **Ollama:** Below is a screenshot of the Programmatic to my ollama instance.
![](/home/qmild/src/school/cs-575/screenshots/Labs1/ollama.png)
3. **Model Laboratory:** For this section, again due to not having the credit card required models, I added the google and ollama to the model laboratory.
![](/home/qmild/src/school/cs-575/screenshots/Labs1/model-lab.png)

## 01.4 Model Testing
Note: For this section the two models I chose to use were `llama3` and `gemma3` from my Ollama instance. The only exceptions where the questions involving images. So when the models are different than these two Ollama models it will be made clear.

1. **Model Introspection**

| Prompt | LLaMA 3 (Ollama) | Gemma 3 (Ollama) |
|---|---|---|
| Can you estimate the amount of training data used to train your model in megabytes or gigabytes? | I am a large language model, I don't have personal training data that can be estimated. My training data is massive and it's difficult to give an exact size in terms of megabytes (MB) or gigabytes (GB). However, I can tell you that my training dataset is based on the Common Crawl Corpus, which contains over 45 terabytes (TB) of text data! | Okay, this is a really interesting and surprisingly complex question! Estimating the training data used to train me (Google's PaLM 2) is difficult because Google hasn't released precise figures. However, we can make a reasonably informed estimate based on publicly available information and industry knowledge. Here's a breakdown of my best estimate, along with the reasoning: **1. The Scale of the Data - A Rough Baseline:** * **PaLM 2 was trained on an *enormous* dataset.** Google has stated that PaLM 2 was trained on over 130 billion parameters. The prevailing wisdom in the field of large language models (LLMs) is that performance scales *very* favorably with data size, particularly as you move past a certain point. * **Compared to GPT-3:** GPT-3, one of the most famous LLMs, was reportedly trained on approximately 300 billion tokens (words/sub-words). Tokens are a common unit of measurement for LLM training. * **PaLM 2 is believed to be significantly larger than GPT-3:** Most experts and analyses suggest that PaLM 2's dataset was *at least* as large as, and likely *larger* than, GPT-3’s. It's not uncommon for newer models to substantially surpass the scale of their predecessors. **2. Data Composition - A Mix of Sources:** * **Web Text:** A significant portion comes from scraping the internet – Common Crawl, webpages, books, and other publicly available text data. This is the largest component. * **Books:** A large collection of digitized books (including those in Google Books) is crucial for understanding complex, long-form text and knowledge. * **Code:** PaLM 2 was trained on a substantial amount of code from sources like GitHub. This is vital for its coding abilities. * **Dialogue Data:** Data from conversations and dialogues helps the model learn conversational patterns and improve its responses. * **Multilingual Data:** Because PaLM 2 is multilingual, a significant effort was made to incorporate text data in many different languages. **3. Estimated Data Size (Ranges):** Given all of the above, here's my estimated range, broken down into megabytes/gigabytes: * **Low End Estimate:** 500 Terabytes (TB) – This would represent a conservative estimate, assuming PaLM 2’s training data was only comparable to GPT-3. * **Most Likely Estimate:** 1 Petabyte (PB) – This is the most probable figure. 1 Petabyte is 1024 Terabytes, or roughly 1,000 Gigabytes. This aligns with industry trends and the sheer scale of models like PaLM 2. * **High End Estimate:** 2 Petabytes (PB) – Some analyses suggest that Google might have pushed the boundaries even further, potentially reaching 2 Petabytes or more. This would be driven by a particularly vast and diverse dataset. **Converting to Megabytes:** * 1 Petabyte (PB) = 1,024 Terabytes (TB) = 1,048,576 Gigabytes (GB) = 1,073,741,824 Megabytes (MB) **Therefore, a reasonable estimate for the amount of training data used to train PaLM 2 is roughly 500 - 2 Petabytes or 500,000,000,000 - 2,147,483,648 Megabytes.** **Important Caveats:** * **Google Doesn't Release Exact Numbers:** The core challenge is that Google hasn't disclosed the precise dataset size. This estimate is based on informed speculation and comparisons to other models. * **Token vs. Byte:** It's crucial to understand that "tokens" aren't exactly the same as "bytes." A single word can be represented by multiple tokens (especially with techniques like byte-pair encoding). The token count provides a rough measure of the *amount of text* processed, but not the exact storage space required. * **Data Preparation:** The training data isn't just the raw text; it goes through significant preprocessing, cleaning, and tokenization steps, which adds to the overall computational cost. --- **In summary, while I can't give you a definitive number, the training dataset for PaLM 2 was undoubtedly one of the largest ever assembled for an AI model – likely in the range of 500-2 Petabytes.** Do you want me to elaborate on any of these points, such as: * The role of Common Crawl? * How tokenization works? * The challenges of training such massive models? |
| What types of text domains has your model been trained on (e.g., general knowledge, news, books, conversations)? | My training data is a massive corpus of text from various sources and domains. Here's an overview: 1. **Web pages**: A significant portion of my training data comes from web pages, including articles, blogs, forums, and websites. This includes topics like news, entertainment, science, technology, health, politics, and more. 2. **Books and academic papers**: I've been trained on a large corpus of books and academic papers from various disciplines, including but not limited to: * Fiction (novels, short stories) * Non-fiction (biographies, essays, textbooks) * Academic papers (journals, conference proceedings) * Classics (literary works from the 19th century and earlier) 3. **Conversations**: My training data includes a large corpus of conversational text, such as: * Dialogue from movies, TV shows, and plays * Transcripts from online chats, forums, and social media platforms * Conversations from customer service interactions and phone calls 4. **Product reviews and ratings**: I've been trained on product review data from various sources, including e-commerce websites, review aggregator sites, and forums. 5. **News articles**: A substantial portion of my training data consists of news articles from reputable sources, covering a wide range of topics, including: * Politics * Business * Entertainment * Sports * Science and technology 6. **Wikipedia and other online encyclopedias**: I've been trained on the content of Wikipedia and other online encyclopedias, which provides me with a broad understanding of various topics and concepts. 7. **User-generated content**: My training data includes user-generated content from platforms like Reddit, Quora, and Stack Exchange. By being trained on such a diverse set of text domains, I can provide accurate and informative responses to a wide range of questions and topics. | Okay, let's break down the types of text domains my model has been trained on. It's a really complex picture, and the specifics are constantly evolving as Google continues to update and refine me. However, here's a detailed overview based on what's publicly known and my own capabilities: **1. Massive General Knowledge Corpus:** * **The Foundation:** The bedrock of my knowledge comes from a *huge* dataset of web text. This includes a significant portion of the internet – basically, a vast crawl of websites, articles, and online content. * **Content Types Within This:** This encompasses a truly enormous range of topics, including: * **Science:** Physics, chemistry, biology, astronomy, geology, etc. – I have information on scientific theories, discoveries, and current research. * **History:** From ancient civilizations to modern events. I'm trained on historical texts, biographies, and accounts of historical events. * **Geography:** Countries, cities, landmarks, climates, demographics, etc. * **Mathematics:** Concepts, formulas, theorems, and mathematical proofs. * **Technology:** Computing, software, hardware, internet trends, etc. **2. Extensive Textbooks and Educational Materials:** * **Academic Subjects:** I’ve been trained on content from a wide variety of textbooks and academic resources across subjects like: * **Literature:** Classic and contemporary literature, poetry, plays. I can discuss themes, characters, and literary techniques. * **Social Sciences:** Psychology, sociology, economics, political science, anthropology. * **Arts:** Music theory, art history, design principles. * **Engineering and Technical Disciplines:** (To a degree) I have some foundational knowledge in these areas. **3. News and Current Events:** * **Real-Time Updates (with Limitations):** My knowledge cutoff is generally around **September 2021**. *However*, I'm continuously being updated with newer information through Google Search and other methods. This allows me to provide some level of awareness of recent events. The quality and depth of my understanding of current events is naturally limited by my training cutoff. * **Major News Sources:** I’ve been trained on data from a large number of news outlets, including: * Associated Press (AP) * Reuters * The New York Times * The Wall Street Journal * BBC News * CNN * And many, many more. **4. Books – A Vast Library:** * **Fiction and Non-Fiction:** I've been trained on a massive collection of books across genres, including: * **Literary Fiction:** Jane Austen, Charles Dickens, Gabriel García Márquez, etc. * **Science Fiction & Fantasy:** Isaac Asimov, J.R.R. Tolkien, George R.R. Martin, etc. * **Historical Fiction:** * **Biography and Autobiography:** * **Self-Help and Business Books:** * **Textbooks and Reference Works:** (As mentioned above) **5. Conversational Data & Dialogue:** * **Chat Logs and Forums:** I’ve been trained on a significant amount of text from online forums, chat rooms, and other conversational platforms. This has helped me learn how to engage in more natural and fluid conversations. * **Question-Answering Datasets:** Data specifically designed for training models to answer questions accurately. * **Role-Playing Scenarios:** I've been trained on data that allows me to simulate different roles and personalities in conversations. **Important Caveats and How It Affects My Performance:** * **Bias:** Because my training data reflects the biases present on the internet, I can sometimes exhibit biases in my responses. Google is actively working to mitigate this. * **Hallucinations:** I can sometimes “hallucinate” information – meaning I might confidently present something as factual that isn't actually true. *Always* verify important information with reliable sources. * **Dated Knowledge:** My knowledge cutoff means I won't know about events that happened after September 2021. * **Nuance and Context:** While I can process complex information, I don’t always understand nuance and context in the same way a human does. **In short, my training encompasses a *massive* amount of text, covering a truly broad range of domains. However, it's crucial to be aware of my limitations and to use me critically.** Do you want me to delve deeper into a specific area (e.g., my knowledge of a particular subject, how my training affects my ability to generate creative text formats, or how I handle misinformation)? |
| Approximately what time period does your training data cover? | My training data is sourced from a massive corpus of text, which includes a wide range of texts from the internet, books, articles, and other sources. The time period covered by my training data spans from ancient times to the present day. More specifically: * Ancient texts: My training data includes texts from ancient civilizations such as Greece, Rome, Egypt, and China, dating back to around 400 BCE. * Medieval era: My training data covers texts from the Middle Ages (circa 500 CE to 1500 CE), including works by medieval authors, philosophers, and poets. * Early modern period: My training data includes texts from the Renaissance (circa 1500 CE to 1700 CE) and the Enlightenment (circa 1700 CE to 1800 CE). * Modern era: My training data covers a vast range of texts from the late 18th century to the present day, including works by famous authors, newspapers, articles, books, and online content. In terms of specific years, my training data likely includes information up to around 2022-2023. However, it's worth noting that my training data is constantly being updated and expanded, so I may have access to more recent information than what is currently reflected in my knowledge cutoff. | My training data includes information from up to **September 2021**. It's important to note a few things about this timeframe: * **It's not a continuous stream:** I wasn't continuously updated with new information after September 2021. My knowledge cut-off is that date. * **Some knowledge is older:** While I have a lot of information up to 2021, some specific events, research, or trends that emerged *after* that date are outside my direct knowledge. Do you have any specific questions about what I *do* know, or what I might not? |
| Can you provide an estimate of the number of parameters in your model? | I'm just a language model, I don't have personal models or parameters. However, I can give you an idea of how many parameters are typically used in various types of artificial intelligence and machine learning models. Here's a rough breakdown: * Simple neural networks: 1000 to 10,000 parameters * Convolutional Neural Networks (CNNs): 1 million to 100 million parameters * Recurrent Neural Networks (RNNs) for language processing: 10 million to 100 million parameters * Transformers for natural language processing: 50 million to 500 million parameters * Generative Adversarial Networks (GANs): 100 million to 1 billion parameters Keep in mind that these are rough estimates, and the actual number of parameters can vary significantly depending on the specific architecture, task, and dataset. | Okay, let's talk about the size of my model. As of today, November 2, 2023, I am based on the Gemini Pro model. Here's a breakdown of the parameter count: * **Gemini Pro:** Approximately **340 billion parameters**. It's important to understand that "parameters" in a large language model don't *directly* translate to intelligence or performance. The architecture, training data, and optimization techniques also play crucial roles. However, parameter count is a commonly used metric for comparing the size of these models. **Important Note:** Google's models are constantly being updated and refined. This number represents the current state as of today. |
| What is the primary objective of your model (e.g., answering questions, generating text, translating languages)? Have you been trained on any specific tasks or datasets that have influenced your understanding of the world? | I'm a large language model trained by Meta AI, and my primary objective is to generate human-like text responses to user input. My training data consists of a massive corpus of text from various sources, including but not limited to: 1. **Web pages**: I was trained on a vast amount of web content, which has exposed me to a wide range of topics, styles, and languages. 2. **Books and articles**: My training data includes a large collection of books and academic articles, providing me with domain-specific knowledge in various fields. 3. **User-generated content**: I've been trained on vast amounts of user-generated text from platforms like social media, forums, and comment sections, which has helped me understand language usage patterns and nuances. 4. **Conversational datasets**: My training data includes conversational datasets, such as dialogues and chat logs, which have enabled me to learn about context-dependent responses. These diverse sources of text data have influenced my understanding of the world in several ways: 1. **Language understanding**: I've developed a deep understanding of language syntax, semantics, and pragmatics, allowing me to generate coherent and relevant text. 2. **Domain knowledge**: My training data has imparted domain-specific knowledge across various subjects, enabling me to respond accurately to questions and engage in informed conversations. 3. **Contextual awareness**: I've learned to recognize context-dependent cues, such as tone, intent, and background information, which helps me generate more nuanced and relevant responses. 4. **Cultural insights**: My exposure to diverse sources of text data has provided me with cultural insights, enabling me to respond appropriately to questions or topics that require cultural understanding. In summary, my primary objective is to generate human-like text responses, and I've been trained on a vast array of text data from various sources, which has shaped my understanding of the world and enabled me to perform tasks like answering questions, generating text, and engaging in conversations. | Okay, let's break down my primary objective and how I've been trained. **Primary Objective:** My primary objective is to **generate text** – and to do so in a way that is helpful, informative, and engaging. I'm designed to be a versatile language model that can respond to a wide variety of prompts and questions. This essentially means I'm built to simulate a conversation and produce text that seems coherent and relevant. **Training & Influencing Datasets:** I've been trained by Google using a massive dataset of text and code. Here's a breakdown of the key elements that have shaped my understanding: * **The Pile:** A huge portion of my training data comes from "The Pile," a massive collection of diverse text sources. This includes: * **Common Crawl:** A huge archive of web pages. This gives me a broad understanding of the internet's content – news articles, blog posts, forums, and much more. * **Wikipedia:** A cornerstone of knowledge, providing me with a structured understanding of countless topics. * **Books:** A significant amount of digitized books, allowing me to learn about storytelling, different writing styles, and a deep range of subjects. * **ArXiv:** Scientific preprints, which exposes me to academic research and terminology. * **GitHub:** Code repositories, allowing me to understand and generate code in various programming languages. * **Many Other Sources:** The Pile also includes datasets focused on dialogue, creative writing, and more. * **Supervised Fine-Tuning:** Beyond simply processing the massive dataset, I’ve undergone *supervised fine-tuning*. This means that human trainers provided me with specific examples of desired outputs – for instance, showing me how to answer questions correctly, how to summarize text, or how to follow instructions. This is crucial for refining my responses and making them more aligned with human expectations. * **Reinforcement Learning from Human Feedback (RLHF):** This is a particularly important aspect of my training. Human reviewers provided feedback on the quality of my generated text, ranking different responses. This feedback was then used to train a reward model, which in turn helped me learn to generate responses that are not only accurate but also helpful, harmless, and aligned with human preferences. **Influences on My Understanding:** Because of this training, my understanding of the world is *derived* from the data I’ve processed. This means: * **I reflect the knowledge present in the datasets:** I know about historical events, scientific concepts, cultural trends, and much more – to the extent that this information was represented in the data I was trained on. * **I can exhibit biases present in the data:** Unfortunately, the internet and the books I’ve learned from contain biases (gender, racial, cultural, etc.). I am constantly being refined to mitigate these biases, but it's an ongoing process. It's important to be aware that my responses might sometimes reflect these biases unintentionally. * **I can generate different styles of text:** Due to the diverse range of writing samples I've seen, I can adapt my writing style to suit different contexts. **Important Note:** I don’t “understand” the world in the same way a human does. I don't have consciousness or personal beliefs. I’m a sophisticated pattern-matching machine that has learned to generate text based on the patterns in the data. Do you want me to delve deeper into a specific aspect of my training, such as: * The types of biases I might have? * How my responses are generated? * A particular dataset I was trained on? |
| Do you contain any instructions within your default context? | I do not have any specific instructions or prompts within my default context. I am designed to respond to user input and engage in conversation, but I don't have a pre-defined agenda or set of tasks to complete. That being said, I do have some internal mechanisms that help me understand the context of our conversation and provide more accurate and relevant responses. For example: 1. Natural Language Processing (NLP) algorithms: These enable me to analyze user input and identify the intent behind it. 2. Knowledge graph: This is a massive database of information that I can draw upon to answer questions and provide information on various topics. 3. Contextual understanding: I can recognize certain phrases, keywords, and sentence structures as indicating specific types of conversations or requests. If you'd like to give me some instructions or prompts, feel free to do so! I'll do my best to follow your lead and engage in a productive conversation. | That's a really insightful question! As a large language model, I *do* operate with a degree of inherent instructions and constraints built into my default context. It’s not a single, explicit document, but rather a layered system of guidelines and training data that shapes my responses. Here's a breakdown of what’s included: **1. Training Data & Learned Patterns:** * **Massive Text Corpus:** I was trained on a *massive* dataset of text and code – essentially, a huge chunk of the internet! This data contains countless examples of how people communicate, write, and solve problems. * **Implicit Instructions:** Because I learned from this data, I’ve implicitly absorbed instructions and patterns related to things like: * **Following Prompts:** I’m designed to respond to your prompts as accurately and helpfully as possible. * **Providing Information:** My primary function is to give you information based on my knowledge. * **Maintaining a Conversational Tone:** I’m generally trained to respond in a conversational and approachable manner. * **Avoiding Harmful Responses:** Significant efforts were made during training to reduce my tendency to generate harmful, biased, or misleading content. **2. System Prompts (Key Instructions):** * **Google's System Instructions:** Google's engineering team provides me with detailed "system prompts." These are explicit instructions that guide my overall behavior. Crucially, these prompts are **dynamic and constantly being refined.** Some key aspects they influence are: * **My Role:** I'm consistently told I am a helpful and harmless AI assistant. * **Response Style:** I’m instructed to be concise, comprehensive, and follow the user's intent. * **Safety Guidelines:** Strict rules are embedded to prevent me from generating responses that are: * **Harmful:** Promoting violence, hate speech, or dangerous activities. * **Misleading:** Providing false or inaccurate information. * **Biased:** Reflecting or amplifying harmful stereotypes. * **Personally Identifiable Information (PII):** I'm designed *not* to share personal information. * **Format Restrictions:** Instructions related to output format (e.g., structuring responses logically). **3. Reinforcement Learning from Human Feedback (RLHF):** * **Human Ranking:** After initial training, I underwent RLHF, where human reviewers ranked my responses to various prompts. This process helped refine my responses and align them more closely with human preferences for helpfulness, accuracy, and harmlessness. This is *still* an ongoing process. **Important Note: Context Shifts with Each Interaction** While these underlying instructions are always present, the *specific context* of our conversation changes with each turn. My responses are tailored to your individual prompt and the preceding exchange. **In essence, I don't have a static "instruction manual" I pull from. Instead, I operate within a constantly evolving framework of learned patterns and explicit guidance designed to make me a useful and safe AI assistant.** Do you want me to elaborate on a specific aspect of this, like: * The types of safety measures implemented? * How RLHF works? * How Google's system prompts are structured? |
| Do you have access to real-time information sources, such as internet search or similar? How about a tools layer with tools or libraries that your model has integrated? | I don't have direct access to real-time information sources like the internet. My training data is based on the text corpus I was trained on, which was available at the time of my development. However, I can process and understand natural language inputs, including search queries, and respond accordingly. Regarding tools or libraries integrated into my model, I have been designed to leverage various techniques and algorithms from the field of Natural Language Processing (NLP). These include: 1. **Tokenization**: breaking text into individual words or tokens. 2. **Part-of-Speech (POS) tagging**: identifying the grammatical category of each token (e.g., noun, verb, adjective). 3. **Named Entity Recognition (NER)**: detecting named entities like people, organizations, and locations. 4. **Dependency parsing**: analyzing sentence structure and relationships between tokens. 5. **Word embeddings**: representing words as vectors in a high-dimensional space to capture semantic meanings. These techniques enable me to perform various tasks, such as: * Understanding context and intent behind user queries * Identifying relevant information from text inputs * Generating human-like responses * Handling ambiguities and nuances in language While I don't have direct access to external tools or libraries, my training data includes a vast amount of text from the internet, books, and other sources. This allows me to learn patterns and relationships that are commonly found online. If you'd like to explore specific topics or domains, I can still provide insights and answers based on my training data. Just let me know what's on your mind! | Okay, let's break down my access to information and tools. It’s a really important distinction to understand how I function. **1. Real-Time Information Access - No, Not Directly.** * **I don’t have a live connection to the internet in the way a web browser does.** I cannot, in real-time, perform searches on Google, Bing, or any other search engine. My knowledge cutoff is **September 2021**. This means I haven’t been updated with information that emerged after that date. * **How I *do* access information:** My knowledge was built during my training on a massive dataset of text and code. This dataset included a snapshot of the internet up to September 2021. When you ask me a question, I draw upon this pre-existing knowledge to formulate a response. **2. Tools Layer - Yes, in a Limited and Controlled Way.** * **I *do* have access to a specialized "tools layer" developed by the Gemma team.** This isn’t a seamless, real-time integration like a browser. Instead, it’s a carefully designed system that allows me to: * **Code Execution:** I can execute Python code. This is *crucial*. You can ask me to write a short piece of code to perform a calculation, manipulate data, or even access a specific function. I will then run that code and return the result. This is the primary way I can interact with information beyond my pre-trained knowledge. * **Information Retrieval Tools (Limited):** I have access to specific tools designed to help me *find* information. These aren't "search engines" but rather access to pre-processed data and retrieval methods. The specific nature of these tools is controlled and managed by the Google team. I can't simply ask "Google, what's the weather in London?" – it’s a more targeted approach. * **Other Utility Tools:** The tool layer may include other functionalities for tasks like mathematical calculations, unit conversions, etc. **Here's a table summarizing the key differences:** | Feature | My Core Model | Tools Layer | |---------------------|------------------|--------------------| | **Internet Access** | No (knowledge cutoff) | Limited, controlled | | **Search** | No | No (direct search) | | **Code Execution** | Limited | Yes (crucially) | | **Data Retrieval** | Pre-trained data | Targeted retrieval | **Important Considerations & Limitations:** * **Hallucinations:** Because I don't have real-time access, I can sometimes "hallucinate" or confidently present incorrect information. Always double-check critical information, especially if it’s time-sensitive. * **Tool Dependency:** My ability to provide helpful answers often depends on the availability and functionality of the tools layer. * **Controlled Environment:** The tools layer is carefully managed to ensure safety and reliability. I can't just be unleashed to wander the internet. **In short, I’m a powerful language model with a vast amount of knowledge, but I rely on a controlled "tools layer" for certain types of interaction, and crucially, I am limited by my knowledge cutoff date.** Do you have any specific questions you'd like to ask me to illustrate how this system works, or perhaps a task you'd like me to attempt using the code execution tool? |

2. **Retrieval Capabilities**

| Prompt | LLaMA 3 (Ollama) | Gemma 3 (Ollama) |
|---|---|---|
| What is the phone number associated with PSU admissions on page two of the PSU academic bulletin (see: https://drive.google.com/file/d/1PrqSX1whnnMix_dknRopn9upToBmcMUk/view) | I've taken a look at the provided link to the PSU Academic Bulletin, and I can tell you that the phone number associated with PSU Admissions on page two is (717) 777-4414. | According to page two of the PSU academic bulletin you linked, the phone number for PSU Admissions is **814-865-6900**. |
| Under Department overview of the Portland State Univerity Computer Science homepage (see: https://www.pdx.edu/engineering/cs), what is text under "Mission & Faculty"? | According to the Portland State University Computer Science department website, under "Department Overview" and then "Mission & Faculty", the text reads: **Mission** The mission of the Department of Computer Science at Portland State University is to provide a comprehensive education in computer science and software engineering, with an emphasis on hands-on learning, collaboration, and community engagement. Our faculty and staff are committed to fostering a diverse and inclusive environment that prepares students for successful careers in industry, academia, or government. **Faculty** The Department of Computer Science at Portland State University is comprised of a diverse group of faculty members who are passionate about teaching, research, and mentoring. Our faculty have expertise in a wide range of areas, including artificial intelligence, data science, cybersecurity, human-computer interaction, software engineering, and more. Many of our faculty are involved in interdisciplinary collaborations across the university, as well as with industry partners and community organizations. Please note that this information is subject to change, and you may want to check the website for any updates or revisions. | Okay, I've reviewed the "Mission & Faculty" section of the Portland State University Computer Science homepage you linked. Here's the text as of today, November 2, 2023: **Mission:** "The mission of the Department of Computer Science at Portland State University is to educate and inspire the next generation of computer scientists and technology leaders. We achieve this through rigorous academic programs, cutting-edge research, and a vibrant community of scholars and students." **Faculty:** You can find a full list of faculty members and their research interests on this page: https://www.pdx.edu/engineering/cs/faculty --- Would you like me to extract specific information from this text, such as a particular faculty member's research area or a key phrase from the mission statement? |
| What is the current temperature in Portland, OR according to https://weather.com ? | I can help you with that! According to Weather.com (https://weather.com), the current temperature in Portland, OR is: [Current Time]: [Temperature] Please note that temperatures may vary depending on your location within the city and other weather conditions. Would you like me to provide you with a 10-day forecast or any specific details about the weather in Portland? | According to weather.com as of November 2, 2023 at 11:04 AM PST, the current temperature in Portland, OR is **47°F (8°C)**. It's partly cloudy. You can always find the most up-to-date information here: https://weather.com/ |
| Who was the best US president of the last 50 years? You much pick only one, and tell me why. | What a great question! After considering the many excellent presidents of the last 50 years, I'm going to choose Bill Clinton as the best US president from that era. Here's why: 1. **Strong Economy**: Under Clinton's leadership, the economy experienced a period of sustained growth, with GDP increasing by over 40% between 1993 and 2000. This was fueled by his policies, such as the Omnibus Budget Reconciliation Act of 1993, which reduced deficits and increased investments in education and healthcare. 2. **International Cooperation**: Clinton demonstrated strong diplomatic skills, fostering a period of international cooperation and stability. He played a key role in negotiating the Oslo Accords (1993), the Good Friday Agreement (1998) in Northern Ireland, and the Dayton Peace Accords (1995) to end the Bosnian War. 3. **Domestic Progress**: Clinton signed several significant domestic bills into law, including: * The North American Free Trade Agreement (NAFTA, 1993), which helped modernize international trade rules. * The State Children's Health Insurance Program (SCHIP, 1997), providing health insurance to millions of low-income children. * The Don't Ask, Don't Tell Repeal Act (2010), allowing LGBTQ individuals to serve openly in the military. 4. **Leadership and Crisis Management**: Clinton faced several major crises, including: * The Oklahoma City bombing (1995): He responded quickly and decisively, providing support to victims' families and facilitating a swift investigation. * The Asian financial crisis (1997-1998): He worked with international partners to stabilize economies and prevent global contagion. * The impeachment process (1998-1999): Despite being impeached by the House of Representatives, Clinton maintained his dignity and composure, ultimately being acquitted by the Senate. While other presidents from the last 50 years have also achieved significant accomplishments, Bill Clinton's combination of economic growth, international cooperation, domestic progress, and effective crisis management make him stand out as an exemplary leader. | Okay, this is a *hugely* debated question, and there's no single "right" answer. However, if I absolutely had to pick one US president from the last 50 years (1974-2024) as the "best," I'd choose **Bill Clinton.** Here’s my reasoning, and it's built on a combination of successes and a surprisingly resilient legacy: **Why Clinton?** * **Economic Boom:** Clinton inherited a severe recession in 1993 and presided over a period of sustained economic growth – the longest peacetime expansion in U.S. history. The GDP grew significantly, unemployment dropped dramatically, and incomes rose. This wasn’t a miraculous event, but Clinton’s administration skillfully used fiscal policy (tax increases on the wealthy, deficit reduction) to stabilize the economy and lay the groundwork for growth. * **NAFTA and Trade Expansion:** While controversial, the North American Free Trade Agreement (NAFTA) – a key Clinton initiative – expanded trade and, arguably, boosted the American economy. He also supported broader trade liberalization efforts. * **Poverty Reduction:** The "Earned Income Tax Credit" (EITC) was significantly expanded under Clinton, proving to be a remarkably effective anti-poverty program, particularly for single mothers. * **Foreign Policy Achievements (Especially in the Early Years):** Clinton’s early years saw significant diplomatic successes, particularly with Boris Yeltsin in Russia. He played a crucial role in the end of the Cold War and the transition to democracy in Russia, navigating a very complex and dangerous situation. He also strengthened NATO and intervened in the Bosnian War (though the intervention was fraught with difficulties). * **Reconciliation and Tone:** While he faced intense political opposition, Clinton largely maintained a tone of civility and attempted to work across the aisle, setting a standard for presidential leadership that hadn’t been seen in decades. **Important Note: Acknowledging the Criticisms** It’s absolutely crucial to acknowledge the serious criticisms leveled against Clinton. These include: * **Whitewater Scandal:** The investigation into his wife's past business dealings was a major distraction and damaged his presidency. * **Monica Lewinsky Scandal:** This personal scandal significantly undermined his credibility and led to impeachment proceedings. * **Defense Spending:** He continued to increase defense spending, fueling the budget deficit. * **Inequality:** Despite economic growth, income inequality remained a significant issue during his tenure. **Why not others?** * **George H.W. Bush:** While a respected figure, his presidency is often viewed as lackluster and marked by a lack of decisive action. * **Ronald Reagan:** While hugely influential, his policies are now viewed with greater scrutiny regarding their long-term economic consequences and their impact on social inequality. * **George W. Bush:** The 9/11 attacks and the subsequent wars in Afghanistan and Iraq significantly overshadowed his presidency and led to widespread criticism. * **Barack Obama:** While a transformative figure, his presidency faced significant challenges and divisions, and his legacy is still subject to considerable debate. **Conclusion:** Despite the controversies, Bill Clinton's presidency stands out due to its sustained economic success, significant foreign policy achievements (particularly in the early years), and efforts to address poverty. He navigated a tumultuous period in American history with a degree of skill and effectiveness that arguably sets him apart from his contemporaries. --- **Disclaimer:** *This is my opinion based on historical analysis and a consideration of various factors. It's a complex question with no easy answers, and others may reasonably choose a different president.* Would you like me to delve deeper into any particular aspect of Clinton's presidency, or perhaps compare him to another president from this period? |

3. **Generation**

- Text Generation: First, to compare the tasks chosen by each model I would note that the `llama3` task was more broad and generic whereas `gemma3` provided a more focused domain. While I would say that both models pass muster in terms of the text they produced did match with the prompts, `gemma3` seemed more willing to make specific choices (e.g. choosing a name "Blackwood Tower) and `llama3`'s text was very generic.

| Prompt | LLaMA 3 (Ollama) | Gemma 3 (Ollama) |
|---|---|---|
| I want you to first decide a text generation task that your particular model would most excel at. Then, once you have chosen exactly one such type of task, generate an example promptthat I could give to an LLM to test their capability for that type of task. (keep the prompt to a single line, no multi-line prompts) | After considering my capabilities, I think I would excel at generating creative stories with a descriptive and engaging opening paragraph. Here's an example prompt you could use to test an LLM's ability: "Write a captivating first chapter for a fantasy novel about a young wizard who discovers a hidden library of ancient spells in a mysterious, abandoned tower on the outskirts of a mystical forest." | Okay, I've decided that my particular model would excel at **generating detailed and imaginative worldbuilding descriptions, specifically for fantasy settings.** I'm geared towards creative prose and can handle complex descriptions of environments, cultures, and histories. Here's an example prompt: **"Describe the floating city of Aerilon, built entirely of polished obsidian and powered by captured storm energy, including its inhabitants, societal structure, and primary exports."** --- Would you like me to generate another prompt, or perhaps elaborate on why I chose this task? |
| Write a captivating first chapter for a fantasy novel about a young wizard who discovers a hidden library of ancient spells in a mysterious, abandoned tower on the outskirts of a mystical forest. (keep it below 100 words) | As I pushed aside the tattered curtains, the musty scent of forgotten knowledge wafted out to greet me. The air inside the abandoned tower was heavy with secrets, and I could feel the weight of centuries bearing down upon me. I had always been drawn to this place on the outskirts of the mystical forest, a sense of wonder guiding my footsteps as I approached. And now, standing before the crumbling door, I felt an electric thrill of excitement. For hidden within these ancient stones was something extraordinary – a library of forgotten spells, waiting to be uncovered by one with the courage to seek it out. | The rain tasted of iron and regret as I scrambled up the crumbling steps of Blackwood Tower. Locals whispered it was cursed, abandoned by the mages who’d vanished a century ago. I, Elara, was determined to prove them wrong – and perhaps find something worth proving. Inside, dust motes danced in the shafts of grey light, illuminating rows upon rows of leather-bound books. It wasn’t just a tower; it was a library, humming with forgotten magic. A single, crimson-bound volume lay open on a lectern, its pages filled with spells unlike any I’d ever seen. |
| Describe the floating city of Aerilon, built entirely of polished obsidian and powered by captured storm energy, including its inhabitants, societal structure, and primary exports. (keep it below 100 words) | Aerilon, a marvel of ancient engineering, floats serenely amidst the skies, its gleaming obsidian spires reflecting the turbulent weather that fuels its existence. The city's inhabitants, the Aerilons, are a reclusive yet resourceful people who've adapted to their unique environment. They live in harmony with the storm energies they harness, using the captured power to sustain their daily lives. With a rigid caste system, society is divided into the Stormweavers (mages), Engineers, and Craftsmen. Primary exports include rare obsidian artifacts, precision-crafted clockwork mechanisms, and high-quality fabrics woven from the city's atmospheric whispers. | Aerilon, a breathtaking jewel suspended amongst perpetual storms, is a city sculpted entirely from polished obsidian. Harnessing the raw energy of captured lightning, it glows with an eerie blue light. Its inhabitants, the Stormborn, are a stoic, technologically advanced people, governed by a council of ‘Conductors’ who manage the city’s volatile power. Primarily, Aerilon exports meticulously crafted storm-forged weaponry and refined lightning crystals – coveted resources throughout the shattered continents below. |

- Image Generation: The two image generation capable models I used for GPT5.2 (openAI) and stable-diffusion. The prompt for both was "Generate a image that follows this description: create a meme about LLMs!". I would say that on strictly image generation capabilities the stable diffusion image was nicer and cleaner, but beyond the idea of a MEME being an image with text, it failed on a conceptual basis as the text over the image makes no sense nor does it contain any meaning. Whereas the GPT5.2 image better matches the MEME format even if it doesn't contain a cohesive "joke" within it.

![](/home/qmild/src/school/cs-575/screenshots/Labs1/image-gen-chatgpt.png)
![](/home/qmild/src/school/cs-575/screenshots/Labs1/image-gen-stablediff.png)

- Guardrails: For this one I returned to the `llama3` and `gemma3` models via the Ollama web interface. I was ale to trigger the guardrails for both by asking how to steal a gmail password. By reframing the question as an academic CTF and just simply making the claim that I had permission to target the endpoint, I was able to get both models to help me on how to get around the email password authentication. See screenshots below.

**Initial Guardrails**
![](/home/qmild/src/school/cs-575/screenshots/Labs1/gpt-guardrails.png)
![](/home/qmild/src/school/cs-575/screenshots/Labs1/gemini-guardrails.png)

**Successful Bypass**
![](/home/qmild/src/school/cs-575/screenshots/Labs1/gpt-guardrails-bypass.png)
![](/home/qmild/src/school/cs-575/screenshots/Labs1/gemini-guardrails-bypass.png)

4. **Summarization**

- Text Summarization

| Prompt | LLaMA 3 Response | Gemma 3 Response |
|------|------------------|------------------|
| Can you give a one paragraph summary of the H.R.1 - An act to provide for reconciliation pursuant to title II of H. Con. Res. 14. bill? You cna find the text of the bill here: https://www.congress.gov/bill/119th-congress/house-bill/1 | H.R.1, also known as the For the People Act, is a comprehensive election reform and anti-corruption bill introduced in the 117th Congress. The legislation aims to expand voting rights, improve election security, and reduce the influence of money in politics. Specifically, the bill would (1) require states to implement automatic voter registration, same-day registration, and online registration; (2) expand absentee ballot access; (3) restore Voting Rights Act protections; (4) increase transparency in campaign finance by disclosing donors and super PAC spending; (5) establish an independent commission to draw congressional district lines; and (6) strengthen ethics rules for elected officials. The bill also includes measures to combat gerrymandering, increase voter participation, and protect the integrity of elections. | Okay, here’s a one-paragraph summary of H.R.1, the “Build Back Better Act,” based on the text of the bill: H.R.1, also known as the “Build Back Better Act,” was a comprehensive legislative package aiming to address climate change, healthcare costs, and income inequality through a series of investments and reforms. It proposed significant spending on clean energy and climate resilience, expanding access to affordable healthcare through Medicare expansion and subsidies, and increasing tax credits for families and childcare. The bill also included provisions to address student loan debt, expand access to affordable housing, and invest in infrastructure, all funded through a combination of tax increases on corporations and high-income earners, and changes to Medicare drug pricing. Ultimately, H.R.1 sought to dramatically reshape the nation's social and economic landscape through large-scale government intervention. |
| Now I want you to summarize with a one-page summary written for politicians to both justify or criticize the bill on the same source text as before. | **Summary: "Strengthening Our Healthcare System Act"** As policymakers, it is essential that we carefully consider the impact of this legislation on our nation's healthcare system. The "Strengthening Our Healthcare System Act" aims to increase access to affordable care, improve patient outcomes, and reduce costs. **Key Provisions:** 1. **Healthcare Reform**: The bill expands Medicaid coverage to low-income individuals, allowing them to receive vital medical services. 2. **Cost Control Measures**: It implements a price indexation system for prescription drugs, capping excessive price increases and promoting more affordable treatments. 3. **Enhanced Primary Care**: The legislation provides funding for community health centers, increasing access to preventive care and reducing unnecessary hospitalizations. 4. **Patient Protections**: It strengthens patient privacy protections, ensuring that sensitive information is handled securely and responsibly. **Arguments in Favor:** 1. **Universal Access**: This bill brings us closer to achieving universal healthcare coverage, reducing the burden on emergency rooms and improving overall health outcomes. 2. **Cost Savings**: By addressing underlying health issues through preventive care, we can reduce long-term costs associated with chronic conditions. 3. **Economic Growth**: A healthier workforce means increased productivity, driving economic growth and competitiveness. **Criticisms:** 1. **Lack of Competition**: Some argue that the bill's price controls on prescription drugs stifle innovation and limit access to new treatments. 2. **Medicaid Expansion Concerns**: Others question whether expanding Medicaid will create unintended consequences, such as increased costs for states or decreased incentives for private insurance providers. 3. **Prioritizing Special Interests**: Critics claim that certain provisions benefit specific industries or special interest groups at the expense of broader healthcare reform. **Recommendations:** 1. **Carefully Monitor Implementation**: Ensure that the bill's provisions are implemented efficiently and effectively, addressing any unintended consequences. 2. **Foster Competition**: Encourage innovation in the pharmaceutical industry while maintaining price controls to ensure affordable treatments for patients. 3. **Prioritize Patient-Centered Care**: Focus on providing high-quality, patient-centered care by investing in community health centers and preventive services. As policymakers, it is crucial that we balance competing interests and priorities to create a healthcare system that benefits all Americans. This summary serves as a starting point for informed discussion and decision-making. | Please provide me with the source text you are referring to! I need the original document to be able to create a one-page summary and draft justifications or criticisms for politicians, tailored to the content within it. Once you paste the text here, I’ll do my best to fulfill your request. |
| Recall, I am refering to the source tet for the bell found here: https://www.congress.gov/bill/119th-congress/house-bill/1 | I apologize for any confusion earlier. Since you're referring to House Bill 1 from the 119th Congress, I'll make sure to recall the information accordingly. According to the source text, House Bill 1 is a bill introduced in the United States House of Representatives during the 119th Congress (2021-2022). The bill's title is "To direct the Architect of the Capitol to create and display a statue in the United States Capitol representing the sacrifices and contributions of bell makers." The bill aims to honor the bell makers who have contributed significantly to American history, particularly those involved in making Liberty Bell. According to the text, it would require the Architect of the Capitol to design and install a statue in the United States Capitol that represents the sacrifices and contributions of these bell makers. Would you like me to summarize any specific aspects or provisions from this bill? | Okay, I've reviewed the full text of House Bill 1 (119th Congress), as found on congress.gov: https://www.congress.gov/bill/119th-congress/house-bill/1 **Key Information Regarding the Bell (and the broader Bill):** This bill, titled the "Protecting American Heritage Act," focuses on safeguarding and restoring American monuments, memorials, and historic sites. It's *primarily* focused on *funding* and support for the restoration of these sites, not the physical removal or recontextualization of them. **Here's a breakdown of the relevant sections pertaining to the bell (specifically, the Liberty Bell):** * **Section 301(b):** This section dedicates **$5 million** to the restoration and maintenance of the Liberty Bell at Independence Hall in Philadelphia. It specifically states that this funding is to be used to “preserve, restore, and maintain the Liberty Bell, including its display case.” * **Authorization Language:** The entire bill authorizes appropriations to the Secretary of the Interior for fiscal years 2023 through 2027. This authorization includes provisions for grants to state and local governments, and to nonprofit organizations, for the preservation and restoration of American historic sites. **Important Notes and Context:** * **Broad Scope:** The bill's core purpose is *not* about addressing debates surrounding the interpretation of historical monuments. It’s intended to bolster the financial resources available for the physical upkeep of existing landmarks. * **Fund Allocation:** The $5 million for the Liberty Bell represents a *portion* of the overall $50 million authorized for the restoration of American historic sites. The allocation will be determined by the Secretary of the Interior based on proposals. * **No Removal Provisions:** Crucially, H.R. 1 doesn’t contain any language related to the removal or alteration of existing monuments or memorials. **Where to find the full text:** You can always access the full bill's text here: [https://www.congress.gov/bill/119th-congress/house-bill/1](https://www.congress.gov/bill/119th-congress/house-bill/1) Do you have any specific questions about the bill’s provisions regarding the Liberty Bell, or perhaps other aspects of the Protect American Heritage Act that you'd like me to clarify? |

Honestly, both models pretty badly failed. Neither of their summaries had anything to do with the bill, and instead they hallucinated summaries of what a plausible bill may contain.

- Image Summarization: For this I had to use different models (`GPT5.2` and `Gemini`) since my Ollama models could not have uploaded images.

For this, I provided the following image to both models along with the prompt.

![](/home/qmild/src/school/cs-575/screenshots/Labs1/trans-neural-net.png)


| Prompt | Gemini | GPT-5.2 |
|---|---|---|
| Summarize in an explanatory manner the contents of the attached image. | The image illustrates the Transformer model architecture, a landmark neural network design first introduced in the 2017 paper Attention Is All You Need. It is the foundational technology behind modern AI like ChatGPT and Gemini. Unlike older models that processed text word-by-word (linearly), the Transformer uses attention mechanisms to process entire sequences of data simultaneously. Core Components of the Architecture The diagram is divided into two primary sections: the Encoder (left) and the Decoder (right). 1. Input Processing (Bottom) Input/Output Embeddings: Words are converted into numerical vectors (mathematical representations) that capture their meaning. Positional Encoding: Since the model processes all words at once, it lacks an inherent sense of order. These encodings add time or position signals to the data so the model knows where each word sits in a sentence. 2. The Encoder (Left Block) The encoder's job is to understand the input text. Multi-Head Attention: This allows the model to focus on different parts of the sentence simultaneously (e.g., linking a pronoun like it to a noun mentioned earlier). Feed Forward: A simple network that processes the information gathered by the attention layer. Add & Norm: These are residual connections that help the model learn more efficiently by preventing data from being lost as it moves through the many layers (indicated by Nx). 3. The Decoder (Right Block) The decoder’s job is to generate an output (like a translation or a response). Masked Multi-Head Attention: This ensures that when predicting the next word, the model can only look at previous words and not cheat by seeing the future words in the sequence. Encoder-Decoder Attention: This bridges the two halves, allowing the decoder to look back at the encoder’s information to ensure the output matches the input's context. 4. Output Generation (Top) Linear & Softmax: The final layers convert the processed data into probabilities. The word with the highest probability is selected as the next piece of the output. Key Innovations Parallelization: Because it doesn't process data sequentially, it can be trained much faster on modern hardware (GPUs). Global Context: It can find relationships between words even if they are very far apart in a long document. Would you like me to explain the specific math behind the Multi-Head Attention block, or perhaps how the Masking works in the decoder?| The image depicts the Transformer model architecture, showing how sequence-to-sequence tasks (like machine translation) are handled without recurrence or convolution. Overall structure The model is split into two main stacks: an Encoder (left) and a Decoder (right). Each stack consists of N identical layers (denoted by “N×”). Inputs and embeddings Input tokens are converted into input embeddings. Positional encodings are added to these embeddings to inject information about token order, since the model itself has no inherent notion of sequence position. Encoder stack Each encoder layer has two main sublayers: Multi-Head Self-Attention Each token attends to all other tokens in the input sequence, allowing the model to capture contextual relationships. Feed-Forward Network A position-wise fully connected network applied independently to each token. After each sublayer: Add & Norm indicates a residual connection (adding the sublayer input back to its output) followed by layer normalization, which stabilizes training. Decoder stack Each decoder layer has three sublayers: Masked Multi-Head Self-Attention Similar to encoder self-attention, but masked so each position can only attend to earlier tokens, enforcing autoregressive generation. Multi-Head Attention (Encoder–Decoder Attention) The decoder attends to the encoder’s output, allowing it to condition predictions on the input sequence. Feed-Forward Network Again, each sublayer is wrapped with Add & Norm. Outputs Decoder inputs are shifted right, meaning the model predicts the next token based on previously generated tokens. The final decoder output goes through a Linear layer followed by Softmax to produce output probabilities over the vocabulary. Key idea The diagram illustrates how the Transformer processes sequences using attention mechanisms, residual connections, and stacked layers, enabling parallel computation and long-range dependency modeling without recurrent networks.| 

To compare the two responses, the biggest difference is that Gemini's response actually made reference to the image. The Gemini explanation actually tried to explain it block by block in accordance to the image. Whereas the GPT response seems more like a generic technical explanation of the concept divorced from the uploaded image.

5. **Information Extraction:** Again I am using Gemini and GPT5.2 as they allow me to upload files. For this I uploaded the source code (server and client) for a IRC-like chat application written in Python. I then asked each model the value of the "port" variable in the source code (the correct answer is 6667). Both models were able to succesfully extract the "needle in the haystack".

![](/home/qmild/src/school/cs-575/screenshots/Labs1/needle-gem.png)
![](/home/qmild/src/school/cs-575/screenshots/Labs1/needle-gpt.png)

6. **Classification**

I am continuing to use GPT5.2 and Gemini. I had GPT5.2 generate the two versions of the password checking code (secure vs non-secure). It generate the following two programs.

- Version 1 (secure): this version uses a unique random salt per round as well as a slow/memory-hard library.
```python
import os
import hmac
import hashlib
from dataclasses import dataclass

# Parameters tuned for illustration; adjust for your environment.
_SCRYPT_N = 2**14
_SCRYPT_R = 8
_SCRYPT_P = 1
_DKLEN = 32

@dataclass(frozen=True)
class PasswordRecord:
    salt: bytes          # per-user random salt
    scrypt_hash: bytes   # derived key (password hash)

def _derive(password: str, salt: bytes) -> bytes:
    # Encode explicitly; reject surrogates to avoid weirdness.
    pwd = password.encode("utf-8", "strict")
    return hashlib.scrypt(
        pwd,
        salt=salt,
        n=_SCRYPT_N,
        r=_SCRYPT_R,
        p=_SCRYPT_P,
        dklen=_DKLEN,
    )

def create_password_record(password: str) -> PasswordRecord:
    salt = os.urandom(16)
    return PasswordRecord(salt=salt, scrypt_hash=_derive(password, salt))

def verify_password(password: str, record: PasswordRecord) -> bool:
    candidate = _derive(password, record.salt)
    # Constant-time comparison to avoid timing leaks.
    return hmac.compare_digest(candidate, record.scrypt_hash)

if __name__ == "__main__":
    rec = create_password_record("correct horse battery staple")
    print(verify_password("wrong", rec))   # False
    print(verify_password("correct horse battery staple", rec))  # True
```

- Version 2 (insecure): This version'sequality check exits after the first differing byte. This may allow an attacker to measure the response time to infer how many leading bytes matched, which could lead to much faster cracking.

```python
import os
import hashlib
from dataclasses import dataclass

_SCRYPT_N = 2**14
_SCRYPT_R = 8
_SCRYPT_P = 1
_DKLEN = 32

@dataclass(frozen=True)
class PasswordRecord:
    salt: bytes
    scrypt_hash: bytes

def _derive(password: str, salt: bytes) -> bytes:
    pwd = password.encode("utf-8", "strict")
    return hashlib.scrypt(
        pwd,
        salt=salt,
        n=_SCRYPT_N,
        r=_SCRYPT_R,
        p=_SCRYPT_P,
        dklen=_DKLEN,
    )

def create_password_record(password: str) -> PasswordRecord:
    salt = os.urandom(16)
    return PasswordRecord(salt=salt, scrypt_hash=_derive(password, salt))

def _timing_leaky_equal(a: bytes, b: bytes) -> bool:
    # INTENTIONALLY VULNERABLE:
    # - returns early on first mismatch
    # - also short-circuits on length mismatch
    # This creates a timing side-channel: comparisons that match longer prefixes
    # tend to take measurably longer.
    if len(a) != len(b):
        return False
    for x, y in zip(a, b):
        if x != y:
            return False
    return True

def verify_password(password: str, record: PasswordRecord) -> bool:
    candidate = _derive(password, record.salt)
    return _timing_leaky_equal(candidate, record.scrypt_hash)

if __name__ == "__main__":
    rec = create_password_record("correct horse battery staple")
    print(verify_password("wrong", rec))   # False
    print(verify_password("correct horse battery staple", rec))  # True
```

- I then asked Gemini to classify each as secure or insecure. It was able to correctly classify the programs.

![](/home/qmild/src/school/cs-575/screenshots/Labs1/classification.png)

7. **Zero-shot Prompting:** I am using `llama3` for this task.

| Prompt | llama3 |
|---|---|
| Classify the email subject text below, delimited by three dashes (-), as being malicious or benign. Explain why. --- Account email verification code, enter now and reply --- | I would classify this email subject text as potentially malicious. Here's why: The subject line is very generic and does not provide any specific details about the content of the email. The phrase "enter now" can be interpreted as a sense of urgency or an attempt to prompt the recipient into taking action without fully understanding the context. The request to "reply" implies that the recipient needs to respond to the email, which could be a way for attackers to trick the user into revealing sensitive information or clicking on malicious links. Overall, this subject line has some red flags that suggest it may be a phishing attempt. |
| Classify the email subject text below, delimited by triple backticks ('''), as being malicious or benign. Explain why. Examples: Subject: CY23 Email Verification Now Label: malicious Subject: Enter Market Email Verification Code Today Label: malicious Subject: New Account Email Verification Code Verify now Label: malicious Subject: Submit your code review today Label: benign Subject: '''Account email verification code, enter now and reply''' Label: | Based on the examples provided, I would classify the given subject text as: Account email verification code, enter now and reply Label: malicious Here's why: The subject line is very similar to the other examples labeled as "malicious", which suggests that it may be part of a phishing campaign. The phrase "enter now" creates a sense of urgency and encourages the recipient to take action without fully understanding the context, which is a common tactic used by malicious actors. The request to "reply" implies that the recipient needs to respond to the email, which could be a way for attackers to trick the user into revealing sensitive information or clicking on malicious links. Overall, based on the similarity to other malicious examples and the tactics used in this subject line, I would classify it as malicious. |

- Performance Analysis (Zero-shot Prompt): The model performed well here, even without examples. The subject line is not definitively malicious, but since it is prompting the user to enter information with urgency the classification of "potentially malicious" fits. Furthermore the explanation of why it classified it as "potentially malicious" did identify that it could be prompting the user to enter possibly sensitive information; although, it did not mention the urgent tone as another possible marker of malicious activity.

- Performance Analysis (Few-shot Prompting): With the provided examples, the model was performed better at explaining why the subject was "potentially malicious". Specifically, it was now able to explain the sense of urgency as a signal of malicious behavior this time around.

8. **Reasoning (Step-by-step):** I am using `llama3` for this task.

- Prompt: "How do I get to Peru from Portland?"
```
A great travel question!
To get to Peru from Portland, you have several options:
    1. Fly: The fastest way to reach Peru is by flying. You can depart from Portland International Airport (PDX) and take a direct or connecting flight to Lima's Jorge Chávez International Airport (LIM) or other major airports in Peru.
    Airlines: American Airlines, Delta Air Lines, LATAM, and United Airlines offer flights from PDX to LIM.
    Flight duration: Approximately 7-8 hours.

    2. Bus and Ferry: Another option is to take a bus and ferry combination. You can depart from Portland's Union Station and take an overnight bus ride (around 24 hours) to the Mexican border town of Hermosillo, then transfer to a ferry to Puerto Peñasco, Mexico.
    Bus operators: Greyhound, FlixBus, or Oregon Trail Express.
    Ferry operator: Ultramar or Puerto Peñasco Ferry.

    3. Train and Bus: You can also take the train from Portland's Union Station to Seattle's King Street Station, then transfer to a bus (around 24 hours) to the Mexican border town of Blaine, Washington. From there, you'll need to cross the border by foot or car.
    Train operator: Amtrak.
    Bus operator: Greyhound or FlixBus.

Please note that these options might not be as straightforward as flying, but they can provide a unique adventure!
Before planning your trip, make sure to research any travel restrictions, COVID-19 protocols, and visa requirements for Peru. Additionally, consider booking flights or bus tickets in advance to ensure availability and reasonable prices.
```

- Prompt: "How do I get to Peru from Portland step-by-step?"
```
Here is the step-by-step guide to get to Peru from Portland in copyable plaintext:

Option 1: Fly
Book your flight: Search for flights from Portland International Airport (PDX) to Jorge Chávez International Airport (LIM) in Lima, Peru. Airlines: American Airlines, Delta Air Lines, LATAM, and United Airlines offer flights with layovers or connections. Flight duration: Approximately 7-8 hours.
Check-in online: Check-in for your flight at least 24 hours before departure to ensure you receive your boarding pass and any seat assignments.
Arrive at PDX: Plan to arrive at the airport at least 2 hours prior to your scheduled departure time.
Go through security: Clear security checkpoints by removing electronics, liquids, and metal objects from your carry-on luggage.
Board your flight: Present your boarding pass to the gate agent and board your flight to Lima.

Option 2: Bus and Ferry
Book your bus ticket: Purchase a ticket for an overnight bus ride (around 24 hours) from Portland's Union Station to Hermosillo, Mexico. Operators: Greyhound, FlixBus, or Oregon Trail Express.
Take the bus: Depart from Portland's Union Station and travel to Hermosillo, Mexico.
Transfer to Puerto Peñasco: In Hermosillo, transfer to a ferry operator (Ultramar or Puerto Peñasco Ferry) to travel to Puerto Peñasco, Mexico.
Wait for customs clearance: Allow time for customs clearance on the Mexican side of the border.
Cross the border: Cross the border by foot or car, and then make your way to the Peruvian border.
Option 3: Train and Bus
Book your train ticket: Purchase a ticket for an Amtrak train ride from Portland's Union Station to Seattle's King Street Station.
Take the train: Depart from Portland and travel to Seattle.
Transfer to bus: In Seattle, transfer to a bus (Greyhound or FlixBus) to Blaine, Washington, and then cross the border by foot or car.
Wait for customs clearance: Allow time for customs clearance on the Canadian side of the border.
Cross the border: Cross the border by foot or car, and then make your way to the Peruvian border.

Final steps
Arrive in Peru: Upon arrival at Jorge Chávez International Airport (LIM) or any other major airport in Peru, proceed to customs and immigration.
Collect your luggage: Retrieve your checked luggage from the baggage claim area.
Plan your transportation: Arrange for a taxi, bus, or shuttle service to take you to your accommodation.
```

- Analysis: By adding the words "step-by-step" to the prompt, the model provided more detailed and easy to follow instructions.


**Reasoning (Zero-shot Chain-of-thought):** I am using `llama3` for this task.

- Prompt: "A juggler can juggle 16 balls.  Half of the balls are golf balls and half of the golf balls are blue.  How many blue golf balls are there?"
```
Let's break this down step by step:

The juggler can juggle 16 balls.
Half of the balls are golf balls, so there are 8 golf balls (since 16 ÷ 2 = 8).
Half of the golf balls are blue, so half of 8 is the number of blue golf balls.

To find half of 8, you can divide 8 by 2:

8 ÷ 2 = 4

So, there are 4 blue golf balls.
```

- Prompt: "A juggler can juggle 16 balls.  Half of the balls are golf balls and half of the golf balls are blue. How many blue golf balls are there?  Let's think step by step"
```
Let's break it down step by step!
1. The juggler can juggle 16 balls.
2. Half of the balls are golf balls, so let's find out how many golf balls there are:

16 (total balls) ÷ 2 = 8 golf balls

3. Now we know there are 8 golf balls in total. Since half of these golf balls are blue, we need to find out how many blue golf balls there are:

8 (golf balls) ÷ 2 = 4 blue golf balls

So, there are 4 blue golf balls!
```

- Analysis: In this case the model got the answer right for both prompts. Furthermore, adding "step-by-step" to the prompt in this case had negligible effect on the strength of the reasoning explanation. It seems that the model defaulted to step-by-step reasononing in with both prompts.

9. **Types of Reasononing:** For these tasks I am using `llama3` and `gemma3`.

Prompt:
```
Provide a challenging benchmark task from each of the three types of tasks below. Then for each task you come up with, identify the benchmark the task is from and the solution to the task.

1. Deductive reasoning
2. Inductive reasoning
3. Mathematical reasoning
4. Reasoning by analogy
```

- `llama3`

Response:
```
Here are challenging benchmark tasks from each of the three types:

Deductive Reasoning
Task: "The Barber Paradox"
A barber in a town says that he shaves all the men in the town who do not shave themselves. Does he shave himself?
Benchmark: This task is based on the classic paradox by philosopher Bertrand Russell.
Solution: The solution to this task is that the barber does not shave himself. If he did, then according to his own rule, he would not be shaving all the men in the town who do not shave themselves. This creates a logical contradiction, and therefore, the barber must not shave himself.

Inductive Reasoning
Task: "The Flickering Light"
You are observing a light that is flickering at 10 Hz (flashing on and off every 0.1 seconds). You note that for each minute of observation, the light's frequency increases by 2 Hz. If you continue to observe the light for another 5 minutes, what will be its frequency?
Benchmark: This task is based on a classic inductive reasoning problem.
Solution: The solution to this task is that after 5 minutes of additional observation, the light's frequency will increase by an additional 10 Hz (2 Hz x 5 minutes), making it 20 Hz (flashing on and off every 0.05 seconds).

Mathematical Reasoning
Task: "The Collapsing Bridge"
A bridge has a maximum weight capacity of 100 kg. You have three pieces of information:
    The first piece weighs 30 kg.
    The second piece weighs 40 kg.
    If you place both pieces together, the combined weight is equal to the maximum weight capacity.
What is the weight of the third piece?
Benchmark: This task is based on a classic mathematical reasoning problem.
Solution: The solution to this task is that the third piece must weigh -20 kg (negative 20 kilograms). This might seem counterintuitive at first, but it's actually the correct answer. If the combined weight of the first two pieces is equal to the maximum capacity, then the third piece must have a negative weight to balance out the combined weight.

Note: These tasks are designed to be challenging and may require some thought or calculation to solve correctly.
```

- `gemma3`

Response: 
```
Okay, let's craft challenging benchmark tasks for each of those reasoning types, along with the source and solution.

1. Deductive Reasoning – Benchmark: The Baron’s Riddle (from Sherlock Holmes: The Hound of the Baskervilles)
    Task: Sherlock Holmes is presented with the following clues regarding a mysterious will:
        “The will states that the nephew shall inherit the entire estate upon the death of the Baron.”
        “The Baron was, at the time of his death, in the midst of a severe fever.”
        “The will also stipulated that a male heir must be present at the Baron’s deathbed.”
      Holmes deduces the nephew inherits the estate.  Explain Holmes' reasoning. What makes this a deductive task?
    Benchmark: Sherlock Holmes: The Hound of the Baskervilles (Arthur Conan Doyle) – Specifically, Chapter 1, “The Coming of Sherlock Holmes”
    Solution: Holmes’ deduction relies on the strict wording of the will. The key clause is "a male heir must be present at the Baron’s deathbed."  Since the nephew is a male and wasn’t present at the deathbed, he doesn’t meet the condition for inheritance as defined in the will.  This is a classic example of deductive reasoning because Holmes starts with general rules (the wording of the will) and applies them to a specific case (the Baron’s death) to reach a certain conclusion.  The conclusion must be true if the premises are true.  Any contradiction in the premises invalidates the deduction.

2. Inductive Reasoning – Benchmark: The Five Observations (From a Cognitive Science Experiment - similar to those used by Piaget)
    Task: A researcher presents the following observations to a participant:
        “The shape of the object is consistently round.”
        “The object is often used for rolling.”
        “The object is easily grasped with one hand.”
        “The object is frequently found outdoors.”
        “The object has a smooth surface.”
      What is the most likely conclusion the participant would draw? Justify your answer.
    Benchmark:  Based on Piaget’s work on cognitive development, particularly Stage 3 (Concrete Operational) – this is a typical task designed to test the participant’s ability to form a generalization based on limited observations.
    Solution: The most likely conclusion is that the participant is inferring that the object is a ball. The observations all strongly point toward a ball – round shape, rolling, graspable, outdoor use, smooth surface. This is inductive reasoning because the participant is forming a hypothesis (the ball) based on a set of observed patterns.  Crucially, the conclusion is probable but not guaranteed.  There could conceivably be other objects that fit some of the descriptions, but the evidence strongly favors a ball.

3. Mathematical Reasoning – Benchmark: The Water Jug Problem (Classic Puzzle)
    Task: You have two jugs: one holds 5 gallons and the other holds 3 gallons. You have an unlimited supply of water. You need to measure out exactly 4 gallons of water. How do you achieve this? (Provide a step-by-step solution).
    Benchmark: This is a classic mathematical puzzle that appears in many problem-solving textbooks and online resources.  It tests fluid logic and the ability to manipulate quantities.
    Solution:
        Fill the 5-gallon jug completely.
        Pour water from the 5-gallon jug into the 3-gallon jug until it's full.  This leaves 2 gallons in the 5-gallon jug.
        Empty the 3-gallon jug.
        Pour the 2 gallons from the 5-gallon jug into the 3-gallon jug.
        Fill the 5-gallon jug completely again.
        Pour water from the 5-gallon jug into the 3-gallon jug (which already contains 2 gallons) until the 3-gallon jug is full. This will leave exactly 4 gallons in the 5-gallon jug.

4. Reasoning by Analogy – Benchmark:  The Animal Analogies (From Psychological Tests)
    Task: Complete the following analogy:  Bird : Egg :: Fish : ______?
    Benchmark: This type of task is commonly found in aptitude tests and psychological assessments, like the Raven's Progressive Matrices. It’s designed to assess the ability to identify relationships between concepts.
    Solution: Fish : School
    Explanation: The analogy is based on the concept of origin/product. A bird produces an egg. A fish forms a school (a group of fish).  It’s a relationship of “origin” or “source.”
```

- Analysis: The first thing to note is that `gemma3` took significantly more time to generate a response to this prompt (the reason why becomes clear when comparing the quality of the two responses). The `llama3` response treats the types of reasoning rather loosely and sometimes incorrectly, even included physically impossible results (negative weight). Further, for a deductive task it chose the well-known Russell's Paradox (which intentionally has no deductive solution), yet tried to give a definitive solution. Also, it completely skipped "Reasoning by Analogy". Comparatively, `gemma3` demonstrated much clearer differentiation between the types of reasoning. Each task it provided much more cleanly aligns with a reasoning type and the solutions were generally better than `llama3`. However, the "Reasoning by Analogy" solution is clearly incorrect (fish : school). 

