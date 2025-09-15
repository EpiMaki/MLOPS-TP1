#!/usr/bin/env python

import streamlit as st
import joblib

model = joblib.load("regression.joblib")

size = st.number_input("Insert the desired size")
nb_rooms = st.number_input("Insert the number of bedrooms")
garden = int(st.checkbox("With a garden"))

st.write(model.predict([[size, nb_rooms, garden]]))