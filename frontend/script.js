async function uploadResume() {

    const fileInput = document.getElementById("resumeFile")

    const file = fileInput.files[0]

    if (!file) {
        alert("Upload a resume first")
        return
    }

    const formData = new FormData()

    formData.append("file", file)

    const response = await fetch("http://127.0.0.1:8000/match-jobs", {
        method: "POST",
        body: formData
    })

    const data = await response.json()

    document.getElementById("skills").innerHTML = `
        <h2>Detected Skills</h2>
        <p>${data.skills.join(", ")}</p>
    `

    let jobsHTML = "<h2>Matching Jobs</h2>"

    data.jobs.forEach(job => {
        jobsHTML += `
            <div class="job">
                <h3>${job.title}</h3>
                <p>${job.company}</p>
                <p>Match Score: ${job.match}%</p>
                <a href="${job.link}" target="_blank">
                    Apply Now
                </a>
            </div>
        `
    })

    document.getElementById("jobs").innerHTML = jobsHTML
}