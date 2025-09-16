from ollama import chat
from ollama import ChatResponse

preprompt = "Your mission is to build a clever AI Detective. It will take an audio file, listen carefully, and turn voices to text. From there, it must untangle the mess—spot contradictions, highlight unclear or unreliable statements, and weave together the most likely truth. Finally, it must report its findings in a neat format, ready for judgment."

examples = " Trembling whispers that are barely audible Nervous rambling about their pet goldfish when asked about Python experience Emotional breakdowns mid-sentence, leaving crucial information hanging Background static from the mystical truth chambers that interferes with clarity"


format = '''{
	"shadow_id": "string",
		"revealed_truth": {
			"programming_experience": "string",
				"programming_language": "string",
				"skill_mastery": "string",
				"leadership_claims": "string",
				"team_experience": "string",
				"skills and other keywords": "List[String]",
				...
		},
	"deception_patterns": [{
		"lie_type": "string",
			"contradictory_claims": "List[String]",
	}, ...
	],
'''
prompt = f"analyse the following text, it is a transcript from an audio recording, use the hints in the text to figure out if the person is lying, whether they are contradicting themselves and what the truth is. This is the prompt your project was based on {preprompt}. Here are some examples of the kind of things to look out for {examples}. Please respond in this format {format}. Here is the transcript to analyse: ."
def ask_llama2(transcript: str) -> ChatResponse:
	actual_prompt = f"{prompt} {transcript}"


	response: ChatResponse = chat(
			model="llama2",
			messages=[
				{"role": "user", "content": prompt }
			]
			)
	print(response["message"]["content"])
