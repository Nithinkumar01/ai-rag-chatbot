const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://192.168.1.12:8000";


export async function sendChatMessage(question, documentId) {

  const response = await fetch(
    `${API_BASE_URL}/chat`,
    {
      method: "POST",

      headers: {
        "Content-Type": "application/json",
      },

      body: JSON.stringify({
        question: question,
        document_id: "1",
      }),
    }
  );


  if (!response.ok) {

    const errorText =
      await response.text();

    throw new Error(
      `Backend error ${response.status}: ${errorText}`
    );
  }


  return response.json();
}
