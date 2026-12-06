\# Avish AI



\*\*An AI-powered message assistant that started as a joke and turned into a hands-on automation project.\*\*



\## The idea behind it



This project started as a joke.



I have a friend whose replies to text messages can sometimes sound so artificial that I started calling him an AI. Eventually, I thought: \*What if I actually made an AI website that does what he does?\*



The idea was simple: I wanted to build a website where I could type a question or message, send it to an AI, and get a response that I could pass on to someone asking for help.



At the same time, I wanted to get hands-on experience with \*\*n8n\*\* and become more familiar with workflow automation. Rather than building another generic tutorial project, I thought this would be a fun way to learn by making something ridiculous but functional.



What started as a joke became a project involving local language models, workflow automation, Python, APIs, and browser automation.



And that's how Avish AI happened.



\## What it does



Avish AI connects a simple website to a locally running AI model. When I submit a message, the website sends it to an n8n workflow, which forwards it to a language model running through LM Studio.



The generated response is then sent to a Python Flask backend, which uses Playwright to open WhatsApp Web and place the response in the message composer.



I can review the response and decide whether to send it myself.



In other words, it lets me outsource questionable advice to an AI pretending to be my friend.



\## How it works



```mermaid

flowchart TD

&#x20;   A\[Website] --> B\[n8n Webhook]

&#x20;   B --> C\[LM Studio / Gemma]

&#x20;   C --> D\[n8n HTTP Request]

&#x20;   D --> E\[Python Flask Backend]

&#x20;   E --> F\[Playwright]

&#x20;   F --> G\[WhatsApp Web]

&#x20;   G --> H\[Review and Manually Send]

```



\## Technologies I used



| Technology | What I used it for |

|---|---|

| HTML, CSS, JavaScript | Building the website |

| n8n | Connecting the different services through workflows |

| LM Studio | Running a language model locally |

| Gemma | Generating AI responses |

| Python | Backend logic and automation |

| Flask | Receiving generated responses through an API |

| Playwright | Automating the WhatsApp Web browser |

| python-dotenv | Managing private configuration |



\## What I learned



This project gave me an opportunity to experiment with several technologies and understand how they work together.



Some of the things I worked on:



\- Building and connecting n8n workflows.

\- Sending and receiving data through webhooks.

\- Making HTTP requests between different services.

\- Running a local language model through LM Studio.

\- Connecting a JavaScript frontend to an automation workflow.

\- Building a Python Flask API.

\- Using API token authentication to protect backend requests.

\- Automating browser interactions with Playwright.

\- Managing environment variables and keeping private configuration out of a public GitHub repository.

\- Debugging issues across multiple services rather than looking at each component in isolation.



One of the more interesting parts was getting all the separate components to communicate reliably. A problem in one service could affect the entire chain, which made debugging a useful part of the learning process.



\## Project structure



```text

avish-ai/

├── app.py

├── whatsapp.py

├── index.html

├── script.js

├── style.css

├── requirements.txt

├── .env.example

├── config.example.js

├── .gitignore

└── README.md

```



\## Running the project



\### Requirements



\- Windows

\- Python 3.10 or later

\- Git

\- Docker Desktop

\- n8n

\- LM Studio

\- A compatible local language model

\- A WhatsApp account



\### 1. Clone the repository



```powershell

git clone YOUR\_GITHUB\_REPOSITORY\_URL

cd avish-ai

```



\### 2. Set up Python



```powershell

py -m venv .venv

.\\.venv\\Scripts\\Activate.ps1

pip install -r requirements.txt

python -m playwright install chromium

```



\### 3. Configure environment variables



Copy the example configuration:



```powershell

Copy-Item .env.example .env

```



Edit `.env` and provide your own settings:



```dotenv

WHATSAPP\_CONTACT=YOUR\_WHATSAPP\_CONTACT\_NAME

AVISH\_API\_TOKEN=YOUR\_RANDOM\_SECRET\_TOKEN

```



Generate a strong random token. The same token must be configured in the n8n HTTP Request node.



\### 4. Configure the website



Copy the example configuration:



```powershell

Copy-Item config.example.js config.js

```



Edit `config.js` and enter your n8n Production Webhook URL.



\### 5. Set up LM Studio



1\. Open LM Studio.

2\. Load a compatible local language model.

3\. Start the local server.

4\. Configure n8n to send requests to the LM Studio API.



When n8n runs inside Docker Desktop, use `host.docker.internal` to reach services running on the Windows host.



\### 6. Set up n8n



Create a workflow with the following steps:



1\. A Webhook node to receive messages from the website.

2\. An HTTP Request node to send the prompt to LM Studio.

3\. Processing to extract the generated response.

4\. An HTTP Request node to forward the response to Flask.



Configure the Flask request:



\*\*URL\*\*



```text

http://host.docker.internal:5000/receive

```



\*\*Method:\*\* POST



\*\*Header\*\*



```text

Authorization: Bearer YOUR\_RANDOM\_SECRET\_TOKEN

```



\*\*JSON body\*\*



```json

{

&#x20; "reply": "GENERATED\_REPLY"

}

```



Replace `GENERATED\_REPLY` with the generated response from your workflow.



\### 7. Start the Python backend



```powershell

python app.py

```



The Flask backend listens on port 5000.



Health check:



```text

http://localhost:5000/health

```



\### 8. Start the website



From the project directory, run:



```powershell

py -m http.server 8000

```



\# Avish AI



\*\*An AI-powered message assistant that started as a joke and turned into a hands-on automation project.\*\*



\## The idea behind it



This project started as a joke.



I have a friend whose replies to text messages can sometimes sound so artificial that I started calling him an AI. Eventually, I thought: \*What if I actually made an AI website that does what he does?\*



The idea was simple: I wanted to build a website where I could type a question or message, send it to an AI, and get a response that I could pass on to someone asking for help.



At the same time, I wanted to get hands-on experience with \*\*n8n\*\* and become more familiar with workflow automation. Rather than building another generic tutorial project, I thought this would be a fun way to learn by making something ridiculous but functional.



What started as a joke became a project involving local language models, workflow automation, Python, APIs, and browser automation.



And that's how Avish AI happened.



\## What it does



Avish AI connects a simple website to a locally running AI model. When I submit a message, the website sends it to an n8n workflow, which forwards it to a language model running through LM Studio.



The generated response is then sent to a Python Flask backend, which uses Playwright to open WhatsApp Web and place the response in the message composer.



I can review the response and decide whether to send it myself.



In other words, it lets me outsource questionable advice to an AI pretending to be my friend.



\## How it works



```mermaid

flowchart TD

&#x20;   A\[Website] --> B\[n8n Webhook]

&#x20;   B --> C\[LM Studio / Gemma]

&#x20;   C --> D\[n8n HTTP Request]

&#x20;   D --> E\[Python Flask Backend]

&#x20;   E --> F\[Playwright]

&#x20;   F --> G\[WhatsApp Web]

&#x20;   G --> H\[Review and Manually Send]

```



\## Technologies I used



| Technology | What I used it for |

|---|---|

| HTML, CSS, JavaScript | Building the website |

| n8n | Connecting the different services through workflows |

| LM Studio | Running a language model locally |

| Gemma | Generating AI responses |

| Python | Backend logic and automation |

| Flask | Receiving generated responses through an API |

| Playwright | Automating the WhatsApp Web browser |

| python-dotenv | Managing private configuration |



\## What I learned



This project gave me an opportunity to experiment with several technologies and understand how they work together.



Some of the things I worked on:



\- Building and connecting n8n workflows.

\- Sending and receiving data through webhooks.

\- Making HTTP requests between different services.

\- Running a local language model through LM Studio.

\- Connecting a JavaScript frontend to an automation workflow.

\- Building a Python Flask API.

\- Using API token authentication to protect backend requests.

\- Automating browser interactions with Playwright.

\- Managing environment variables and keeping private configuration out of a public GitHub repository.

\- Debugging issues across multiple services rather than looking at each component in isolation.



One of the more interesting parts was getting all the separate components to communicate reliably. A problem in one service could affect the entire chain, which made debugging a useful part of the learning process.



\## Project structure



```text

avish-ai/

├── app.py

├── whatsapp.py

├── index.html

├── script.js

├── style.css

├── requirements.txt

├── .env.example

├── config.example.js

├── .gitignore

└── README.md

```



\## Running the project



\### Requirements



\- Windows

\- Python 3.10 or later

\- Git

\- Docker Desktop

\- n8n

\- LM Studio

\- A compatible local language model

\- A WhatsApp account



\### 1. Clone the repository



```powershell

git clone YOUR\_GITHUB\_REPOSITORY\_URL

cd avish-ai

```



\### 2. Set up Python



```powershell

py -m venv .venv

.\\.venv\\Scripts\\Activate.ps1

pip install -r requirements.txt

python -m playwright install chromium

```



\### 3. Configure environment variables



Copy the example configuration:



```powershell

Copy-Item .env.example .env

```



Edit `.env` and provide your own settings:



```dotenv

WHATSAPP\_CONTACT=YOUR\_WHATSAPP\_CONTACT\_NAME

AVISH\_API\_TOKEN=YOUR\_RANDOM\_SECRET\_TOKEN

```



Generate a strong random token. The same token must be configured in the n8n HTTP Request node.



\### 4. Configure the website



Copy the example configuration:



```powershell

Copy-Item config.example.js config.js

```



Edit `config.js` and enter your n8n Production Webhook URL.



\### 5. Set up LM Studio



1\. Open LM Studio.

2\. Load a compatible local language model.

3\. Start the local server.

4\. Configure n8n to send requests to the LM Studio API.



When n8n runs inside Docker Desktop, use `host.docker.internal` to reach services running on the Windows host.



\### 6. Set up n8n



Create a workflow with the following steps:



1\. A Webhook node to receive messages from the website.

2\. An HTTP Request node to send the prompt to LM Studio.

3\. Processing to extract the generated response.

4\. An HTTP Request node to forward the response to Flask.



Configure the Flask request:



\*\*URL\*\*



```text

http://host.docker.internal:5000/receive

```



\*\*Method:\*\* POST



\*\*Header\*\*



```text

Authorization: Bearer YOUR\_RANDOM\_SECRET\_TOKEN

```



\*\*JSON body\*\*



```json

{

&#x20; "reply": "GENERATED\_REPLY"

}

```



Replace `GENERATED\_REPLY` with the generated response from your workflow.



\### 7. Start the Python backend



```powershell

python app.py

```



The Flask backend listens on port 5000.



Health check:



```text

http://localhost:5000/health

```



\### 8. Start the website



From the project directory, run:



```powershell

py -m http.server 8000

```



Open the website:



```text

http://localhost:8000

```



Make sure LM Studio, Docker Desktop, n8n, and the Flask backend are running.



\## A small safety feature



I deliberately made the WhatsApp automation stop at the message composer.



The generated response is typed into WhatsApp Web, but it is \*\*not automatically sent\*\*. I wanted to keep a human in the loop so I can review the response before deciding whether to send it.



\## Security



\- Private environment variables are stored in `.env`.

\- The personal website configuration is stored in `config.js`.

\- Both files are excluded through `.gitignore`.

\- WhatsApp browser profiles and authentication sessions are not included in the repository.

\- API tokens and credentials should never be committed.

\- The Flask development server is intended for local use and should not be exposed directly to the public internet.





\## License



No license has been assigned yet.
