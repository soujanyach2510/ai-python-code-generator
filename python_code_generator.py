import streamlit as st
import ollama
import sys
import io

st.title("Python code generator")

prompt=st.text_area(label="provide me the problem statement to generate Python code!")
button=st.button("clickme!")
if button:
    if prompt:

        while True:
            response=ollama.generate(model='llama3.1:latest',prompt=prompt+"\n Note:Output must have only python code,"
            "do not add any other explanations")['response']

            response=response.replace("```","").replace("python","")

            print(response)

            stdout_obj=sys.stdout
            sys.stdout=buffer=io.StringIO()

            try:
                exec(response)
            except Exception as e:
                print(f"got an exception:{e}")

            sys.stdout=stdout_obj
            output=buffer.getvalue()

            if "got an exception" in output:
                prompt=f"""The following code has the error:{output}, for the code:{response}"""
                st.markdown(f'Code has Error, fixing it ....\n{response} \n Error: \n {output}')
            else:
                st.markdown(f'Code is working succesfully.\n{response} \n Sample Output is: \n {output}')
                break
            


        