import os


from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	ExaSearchTool,
	SerperDevTool
)






@CrewBase
class TravelPreferenceParserCrew:
    """TravelPreferenceParser crew"""

    
    @agent
    def travel_preference_orchestrator(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["travel_preference_orchestrator"],
            
            
            tools=[],
            
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def destination_recommendation_specialist(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["destination_recommendation_specialist"],
            
            
            tools=[				ExaSearchTool()],
            
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def travel_transportation_expert(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["travel_transportation_expert"],
            
            
            tools=[				ExaSearchTool(),
				SerperDevTool()],
            
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def hotel_recommendation_specialist(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["hotel_recommendation_specialist"],
            
            
            tools=[				ExaSearchTool(),
				SerperDevTool()],
            
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def travel_weather_risk_analyst(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["travel_weather_risk_analyst"],
            
            
            tools=[				ExaSearchTool(),
				SerperDevTool()],
            
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def local_travel_guide_specialist(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["local_travel_guide_specialist"],
            
            
            tools=[				ExaSearchTool(),
				SerperDevTool()],
            
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def local_transportation_coordinator(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["local_transportation_coordinator"],
            
            
            tools=[				ExaSearchTool(),
				SerperDevTool()],
            
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def travel_budget_optimization_specialist(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["travel_budget_optimization_specialist"],
            
            
            tools=[				ExaSearchTool()],
            
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def itinerary_planning_specialist(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["itinerary_planning_specialist"],
            
            
            tools=[				ExaSearchTool()],
            
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def travel_plan_review_quality_assurance_specialist(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["travel_plan_review_quality_assurance_specialist"],
            
            
            tools=[				ExaSearchTool()],
            
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    

    
    @task
    def parse_travel_preferences(self) -> Task:
        return Task(
            config=self.tasks_config["parse_travel_preferences"],
            markdown=False,
            
            
        )
    
    @task
    def recommend_travel_destinations(self) -> Task:
        return Task(
            config=self.tasks_config["recommend_travel_destinations"],
            markdown=False,
            
            
        )
    
    @task
    def analyze_weather_and_travel_risks(self) -> Task:
        return Task(
            config=self.tasks_config["analyze_weather_and_travel_risks"],
            markdown=False,
            
            
        )
    
    @task
    def search_and_compare_transport_options(self) -> Task:
        return Task(
            config=self.tasks_config["search_and_compare_transport_options"],
            markdown=False,
            
            
        )
    
    @task
    def generate_local_activity_and_experience_recommendations(self) -> Task:
        return Task(
            config=self.tasks_config["generate_local_activity_and_experience_recommendations"],
            markdown=False,
            
            
        )
    
    @task
    def recommend_hotels_and_accommodations(self) -> Task:
        return Task(
            config=self.tasks_config["recommend_hotels_and_accommodations"],
            markdown=False,
            
            
        )
    
    @task
    def plan_local_transportation_between_destinations(self) -> Task:
        return Task(
            config=self.tasks_config["plan_local_transportation_between_destinations"],
            markdown=False,
            
            
        )
    
    @task
    def optimize_trip_budget(self) -> Task:
        return Task(
            config=self.tasks_config["optimize_trip_budget"],
            markdown=False,
            
            
        )
    
    @task
    def build_day_by_day_travel_itinerary(self) -> Task:
        return Task(
            config=self.tasks_config["build_day_by_day_travel_itinerary"],
            markdown=False,
            
            
        )
    
    @task
    def review_and_validate_final_travel_plan(self) -> Task:
        return Task(
            config=self.tasks_config["review_and_validate_final_travel_plan"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the TravelPreferenceParser crew"""

        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.hierarchical,
            verbose=True,


            manager_llm=LLM(model="openai/gpt-4o-mini"),


            chat_llm=LLM(model="openai/gpt-4o-mini"),
        )


