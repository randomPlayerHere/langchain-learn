from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama
load_dotenv()

def main():
    information = """
    Narendra Modi is an Indian politician who has served as the Prime Minister of India since May 2014. 

        Narendra Modi is an Indian politician who has served as the Prime Minister of India since May 2014. 
        Born on September 17, 1950, in Vadnagar, Gujarat, he is a member of the Bharatiya Janata Party (BJP) 
        and the Rashtriya Swayamsevak Sangh (RSS). Before becoming Prime Minister, he served as the Chief 
        Minister of Gujarat from 2001 to 2014. He is known for initiatives like Make in India, Digital India, 
        and Swachh Bharat Abhiyan. Modi has won three consecutive general elections in 2014, 2019, and 2024,
        making him one of the longest-serving Prime Ministers of India. He holds a Master's degree in 
        Political Science from Gujarat University.

    Born on September 17, 1950, in Vadnagar, Gujarat, he is a member of the Bharatiya Janata Party (BJP) 
    and the Rashtriya Swayamsevak Sangh (RSS). Before becoming Prime Minister, he served as the Chief 
    Minister of Gujarat from 2001 to 2014. He is known for initiatives like Make in India, Digital India, 
    and Swachh Bharat Abhiyan.
    """

    summary_template = "Give me the summary of the following information: {information}"
    summary_prompt = PromptTemplate(
        template=summary_template,
        input_variables=["information"]
    )
    # llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.3)
    llm = ChatOllama(model="gemma3:270m", temperature=0.3)
    chain = summary_prompt | llm
    response = chain.invoke(input={"information": information})
    print(response.content)

if __name__ == "__main__":
    main()
