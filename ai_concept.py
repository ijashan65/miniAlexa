from datetime import datetime

def recommend_activity():
    current_hour = datetime.now().hour

    print("\n --- Mini Alexa Activity Recommendations ---")

    if(current_hour >= 5 and current_hour < 12):
        print ( "Mini ALexa : good Morining! ")
        print ("Recommendations: Start your day with exercise.")

    elif current_hour >= 12 and current_hour <17 :
        print("Mini Alexa : good afternoon !")
        print("Recommendations :Focus on Learning something new.")

    elif current_hour >= 17 and current_hour < 21:
        print("Mini Alexa : good Evening! ")
        print("Recommendations : Take a walk or relax.")

    else : 
        print ("Mini Alexa : It's gettinf late!")
        print("Recommendations : Get some rest and sleep well.")

