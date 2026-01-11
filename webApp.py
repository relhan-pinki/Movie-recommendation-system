import streamlit as st
import pandas as pd
import pickle



def recommend(movie):
    index = movies[movies["title"] == movie].index[0]
    distances = similarity[index]
    movie_list = sorted(list(enumerate(distances)), reverse = True, key = lambda x : x[1])[1:6]

    recommended_movie = []
    for i in movie_list:
        recommended_movie.append(movies.iloc[i[0]].title)

    return recommended_movie


movies_dict = pickle.load(open("C:/Users/DELL/Desktop/Practice/Movie Recommendation/movies_dict.sav","rb"))
movies = pd.DataFrame(movies_dict)
similarity = pickle.load(open("C:/Users/DELL/Desktop/Practice/Movie Recommendation/similarity.sav","rb"))


st.title("Movie Recommendation System")

selected_movie_name = st.selectbox(
"Please Select Movie name : ",
movies["title"].values)


if st.button("Recommend"):
    recommendations = recommend(selected_movie_name)
    
    for i in recommendations:
        st.write(i)
