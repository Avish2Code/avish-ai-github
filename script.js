const questionInput = document.getElementById("question");
const trollButton = document.getElementById("trollButton");

const loading = document.getElementById("loading");

const result = document.getElementById("result");
const reply = document.getElementById("reply");

const copyButton = document.getElementById("copyButton");


async function generateTroll() {

    const question = questionInput.value.trim();

    if (!question) {
        questionInput.focus();
        return;
    }


    // UI: start loading

    trollButton.disabled = true;

    result.classList.add("hidden");

    loading.classList.remove("hidden");


    try {

        const webhookUrl = window.AVISH_CONFIG?.N8N_WEBHOOK_URL;

        if (!webhookUrl || webhookUrl.includes("REPLACE_WITH_YOUR_WEBHOOK")) {
            throw new Error("Webhook is not configured. Copy config.example.js to config.js and enter your n8n webhook URL.");
        }

        const response = await fetch(
            webhookUrl,
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    question: question
                })
            }
        );


        if (!response.ok) {
            throw new Error(
                `Server returned ${response.status}`
            );
        }


        const data = await response.json();


        // Show response

        reply.textContent = data.reply;

        result.classList.remove("hidden");


    } catch (error) {

        console.error(error);

        reply.textContent =
            "Something went wrong. Check that n8n is running and listening.";

        result.classList.remove("hidden");


    } finally {

        loading.classList.add("hidden");

        trollButton.disabled = false;

    }
}


/* Button */

trollButton.addEventListener(
    "click",
    generateTroll
);


/* Enter to submit */

questionInput.addEventListener(
    "keydown",
    (event) => {

        if (
            event.key === "Enter" &&
            !event.shiftKey
        ) {

            event.preventDefault();

            generateTroll();
        }

    }
);


/* Copy */

copyButton.addEventListener(
    "click",
    async () => {

        try {

            await navigator.clipboard.writeText(
                reply.textContent
            );

            copyButton.textContent = "Copied!";

            setTimeout(() => {
                copyButton.textContent = "Copy";
            }, 1500);

        } catch (error) {

            console.error(error);

        }

    }
);
