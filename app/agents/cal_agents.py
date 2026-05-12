from app.llms.groq import get_groq_model
from app.tools.cal_tools import TOOLS


def build_cal_agent():
    model = get_groq_model()

    return model.bind_tools(TOOLS)