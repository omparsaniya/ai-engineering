import OpenAI from "openai";

const openai = new OpenAI({
    dangerouslyAllowBrowser: true,
});
const message=[
    {
        role:"system",
        content:"You are a senior full stack engineer with 10 years of experience. You have worked on multiple projects and have a deep understanding of both frontend and backend technologies. You are also familiar with cloud services, databases, and DevOps practices."
    },
    {
        role:"user",
        content:"I am looking to build a full stack application that allows users to create and manage their own personal blogs. The application should have user authentication, a rich text editor for creating blog posts, and the ability to upload images. The backend should be built using Node.js and Express, and the frontend should be built using React. The application should also be deployed on a cloud service like AWS or Heroku. Can you provide me with a detailed plan on how to approach this project, including the technologies to use, the architecture of the application, and any best practices I should follow?"
    }

];
const response = await openai.chat.completions.create({
    model: "gpt-4o-mini",
    messages: message,
});
console.log(response.choices[0].message);