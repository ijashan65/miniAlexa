def demonstrate_preception():
    print("\n ---Mini Alexa Perceptron Demo ---")

    try : 
        x1 = float(input("Did the student attend Class? (0 or 1): "))
        x2 = float(input("Did the student complete homework? ( 0 or 1 ) :"))

        if x1 not in ( 0 , 1) or x2 not in (0, 1):
           print("Mini Alexa : please enter only 0 or 1.")
           return

        w1 = 0.6
        w2 = 0.6
        bias = -0.5

        z = (x1 * w1) + (x2 * w2) + bias

        if z >= 0: 
            output = 1

        else :
            output = 0

        print(f"Weighted sum : {z}")
        print(f"perceptron output : {output}")

        if(output == 1):
            print ("Mini ALexa : Student meets the example criteria.")
        else :
            print("Mini ALexa : student doesn't meet the example criteria.")

    except ValueError : 
        print(" Mini Alexa : Please enter valid numerical inputs.")
