def load_knowledge(path):
    with open(path,"r",encoding = "utf-8")as f:
        lines = []
        for line in f.readlines():
            line = line.strip()
            if line != "":
                lines.append(line)
    return lines


def retrieve(question,lines,top_k = 5):
    hit = []
    for line in lines:
        score = 0
        for word in question:
            if word in line:
                score+=1
                if score >= 5:
                    hit.append(line)
                    break
    return hit[:top_k]

def build_prompt(question,retrieved):
    if retrieved == []:
        return question
    context = ""
    for c in retrieved:
        context += c + '\n'
        prompt = (
                "你是热情并且严格的深圳大学AI问答助手，请务必优先根据资料回答问题,可以自己适当润色"+
            '\n'+"资料："+context+'\n'+"问题："+question
        )
        return prompt