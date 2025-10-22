from flask import Flask, render_template, request, jsonify, abort

app = Flask(__name__)

# In-memory tasks store (id, text, done)
tasks = []
next_id = 1

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/tasks", methods=["GET"])
def list_tasks():
    return jsonify(tasks)

@app.route("/api/tasks", methods=["POST"])
def create_task():
    global next_id
    data = request.get_json()
    if not data or "text" not in data:
        return jsonify({"error": "task text required"}), 400
    task = {"id": next_id, "text": data["text"], "done": False}
    next_id += 1
    tasks.append(task)
    return jsonify(task), 201

@app.route("/api/tasks/<int:task_id>", methods=["PATCH"])
def update_task(task_id):
    data = request.get_json()
    for t in tasks:
        if t["id"] == task_id:
            # toggle done or update text
            if "done" in data:
                t["done"] = bool(data["done"])
            if "text" in data:
                t["text"] = str(data["text"])
            return jsonify(t)
    abort(404)

@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    return "", 204

if __name__ == "__main__":
    # DEBUG for dev only
    app.run(debug=True, port=5000)
