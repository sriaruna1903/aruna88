from flask import Flask, render_template, request, redirect, url_for, Response
from controller.task_controller import *
from model.user_factory import UserFactory
from metrics import metrics

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form["name"]
        role = request.form["role"]

        user = UserFactory.create_user(name, role)

        if user.role == "manager":
            return redirect(url_for("manager_dashboard"))
        else:
            return redirect(url_for("employee_dashboard", name=name))

    return render_template("index.html")


@app.route("/manager")
def manager_dashboard():
    return render_template("manager_dashboard.html")


@app.route("/assign", methods=["GET", "POST"])
def assign_task():
    if request.method == "POST":
        add_task(
            request.form["title"],
            request.form["description"],
            request.form["employee"],
            int(request.form["priority"])
        )
        return redirect(url_for("manage_tasks"))

    return render_template("assign_task.html")


@app.route("/manage")
def manage_tasks():
    tasks = get_all_tasks()
    return render_template("manage_tasks.html", tasks=tasks)


@app.route("/employee/<name>")
def employee_dashboard(name):
    return render_template("employee_dashboard.html", name=name)


@app.route("/mytasks/<name>")
def my_tasks(name):
    tasks = get_employee_tasks(name)
    return render_template("my_tasks.html", tasks=tasks, name=name)


@app.route("/complete/<name>/<title>")
def complete_task(name, title):
    update_status(title, name)
    return redirect(url_for("my_tasks", name=name))


# 🔹 Prometheus metrics endpoint
@app.route("/metrics")
def get_metrics():
    return Response(metrics(), mimetype="text/plain")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
