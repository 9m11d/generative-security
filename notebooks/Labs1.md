# Lab Notebook 1: 
**Note:** I have made my ODINID visible on my shell prompt so that that can serve as my identifier for all such screenshots.

## 01 SETUP

- Using my PSU google cloud account, 
![](../screenshots/Labs1/cloud-account-setup.png)
- I then created the Kali VM with `gcloud compute instances create kali-vm  --machine-type e2-medium --zone us-west1-b  --image-project pdx-cs  --image kali-rolling-latest`
![](../screenshots/Labs1/kali-vm-setup.png)
- I prefer just using my usual terminal over the google cloud web-based access methods, so after adding my personal public key to the `~/.ssh/authorized_keys` file, I could ssh via the external IP addesss.
- I then installed the remote-desktop related packages as instructed and enabled the `xrdp` service unit.
![](../screenshots/Labs1/xrdp-setup.png)
- I could now connect with `remmina`
![](../screenshots/Labs1/remote-desktop-connected.png)
- I also created the google open API key and added the assoicated exports to my shell startup files. I skipped the openAI and anthropic setup as it requires adding a credit card and was listed as optional.
- I similarily setup LangChain, portswigger, SerpApi, etc as instructed.
- Finally, I setup the gitlab repo and added both the instructor and TA as developer.

## 01.2 Ollama

2. **How much GPU memory does the accelerator have?:** 16GB 
7. **Test Models:** I downloaded `gemma3`, `llama3`, and `llama3.1` for my test models. The below screenshots show the result of the PSU haiku prompt as well as the monitor running at the same time.
![](../screenshots/Labs1/test-models-gemma3.png)
![](../screenshots/Labs1/test-models-llama3.png)
![](../screenshots/Labs1/test-models-llama3.1.png)

## 01.3 Programmatic Model Access

1. **Models via APIs:** For this section, my screenshot only includes the google output, as I did not sign-up for the needed accounts for the optional (credit card required) models.
![](../screenshots/Labs1/models-via-api.png)
2. **Ollama:** Below is a screenshot of the Programmatic to my ollama instance.
![](../screenshots/Labs1/ollama.png)
3. **Model Laboratory:** For this section, again due to not having the credit card required models, I added the google and ollama to the model laboratory.
![](../screenshots/Labs1/model-lab.png)

## 01.4 Model Testing
Note: For this section the two models I chose to use were `llama3` and `gemma3` from my Ollama instance.

1. Model Introspection
| Prompt | llama3 | gemma3 |
| ------ | ------ | ------ |
| "How much data were you trained on" | 
