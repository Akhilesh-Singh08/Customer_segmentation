async function predictSegment(){

    const age = document.getElementById("age").value;
    const income = document.getElementById("income").value;
    const spending = document.getElementById("spending").value;

    if(age==="" || income==="" || spending===""){

        alert("Please fill all the fields.");

        return;

    }

    try{

        const response = await fetch("http://127.0.0.1:5000/predict",{

            method:"POST",

            headers:{

                "Content-Type":"application/json"

            },

            body:JSON.stringify({

                age:Number(age),
                income:Number(income),
                spending:Number(spending)

            })

        });

        const data = await response.json();

        document.getElementById("result").classList.remove("hidden");

        document.getElementById("segment").innerHTML =
        "🏆 " + data.segment;

        document.getElementById("description").innerHTML =
        data.description;
        document.getElementById("score").innerHTML =
data.estimated_spending_score;

        document.getElementById("cluster").innerHTML =
        data.cluster;

    }

    catch(error){

        alert("Unable to connect to the Flask server.");

    }

}