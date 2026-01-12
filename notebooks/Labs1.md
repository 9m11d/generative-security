# Lab Notebook 1: 
**Note:** I have made my ODINID visible on my shell prompt so that that can serve as my identifier for all such screenshots.

## 01 SETUP

- Using my PSU google cloud account, 
![../screenshots/Labs1/cloud-account-setup.png]
- I then created the Kali VM with `gcloud compute instances create kali-vm  --machine-type e2-medium --zone us-west1-b  --image-project pdx-cs  --image kali-rolling-latest`
![../screenshots/Labs1/kali-vm-setup.png]
- I prefer just using my usual terminal over the google cloud web-based access methods, so after adding my personal public key to the `~/.ssh/authorized_keys` file, I could ssh via the external IP addesss.
- I then installed the remote-desktop related packages as instructed and enabled the `xrdp` service unit.
![
