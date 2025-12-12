from typing import Dict, Any, Callable, Optional
import asyncio


class WorkflowEngine:
    """Core workflow engine that executes graphs"""
    
    def __init__(self):
        self.tools = self._register_default_tools()
    
    def _register_default_tools(self) -> Dict[str, Callable]:
        """Register default tools for code review workflow"""
        return {
            "extract_functions": self._extract_functions,
            "check_complexity": self._check_complexity,
            "detect_issues": self._detect_issues,
            "suggest_improvements": self._suggest_improvements,
            "calculate_quality": self._calculate_quality,
        }
    
    async def _extract_functions(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """Extract functions from code"""
        code = state.get("code", "")
        # Simple function detection (count 'def' keywords)
        functions = []
        lines = code.split('\n')
        for i, line in enumerate(lines):
            if line.strip().startswith('def '):
                func_name = line.strip().split('(')[0].replace('def ', '')
                functions.append({
                    "name": func_name,
                    "line": i + 1
                })
        
        state["functions"] = functions
        state["function_count"] = len(functions)
        return state
    
    async def _check_complexity(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """Check code complexity"""
        code = state.get("code", "")
        lines = len(code.split('\n'))
        
        # Simple complexity metrics
        complexity_score = 0
        if lines > 100:
            complexity_score += 3
        elif lines > 50:
            complexity_score += 2
        else:
            complexity_score += 1
        
        # Check for nested structures
        indent_levels = [len(line) - len(line.lstrip()) for line in code.split('\n')]
        max_indent = max(indent_levels) if indent_levels else 0
        complexity_score += max_indent // 4
        
        state["complexity_score"] = complexity_score
        state["lines_of_code"] = lines
        return state
    
    async def _detect_issues(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """Detect basic code issues"""
        code = state.get("code", "")
        issues = []
        
        # Check for common issues
        if "TODO" in code or "FIXME" in code:
            issues.append({"type": "todo", "message": "Code contains TODO/FIXME comments"})
        
        if code.count("try:") != code.count("except"):
            issues.append({"type": "exception", "message": "Unmatched try-except blocks"})
        
        # Check for long lines
        long_lines = [i+1 for i, line in enumerate(code.split('\n')) if len(line) > 100]
        if long_lines:
            issues.append({"type": "style", "message": f"Lines exceeding 100 characters: {long_lines[:3]}"})
        
        state["issues"] = issues
        state["issue_count"] = len(issues)
        return state
    
    async def _suggest_improvements(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """Suggest code improvements"""
        suggestions = []
        
        complexity = state.get("complexity_score", 0)
        if complexity > 5:
            suggestions.append("Consider breaking down complex functions into smaller ones")
        
        issue_count = state.get("issue_count", 0)
        if issue_count > 0:
            suggestions.append(f"Address {issue_count} detected issues")
        
        lines = state.get("lines_of_code", 0)
        if lines > 200:
            suggestions.append("Consider splitting this file into multiple modules")
        
        state["suggestions"] = suggestions
        return state
    
    async def _calculate_quality(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate overall quality score"""
        base_score = 100
        
        # Deduct points for issues
        issue_count = state.get("issue_count", 0)
        base_score -= issue_count * 10
        
        # Deduct points for complexity
        complexity = state.get("complexity_score", 0)
        base_score -= (complexity - 3) * 5 if complexity > 3 else 0
        
        # Ensure score is between 0 and 100
        quality_score = max(0, min(100, base_score))
        
        state["quality_score"] = quality_score
        return state
    
    async def execute(
        self, 
        graph: Dict[str, Any], 
        initial_state: Dict[str, Any],
        progress_callback: Optional[Callable] = None
    ) -> Dict[str, Any]:
        """Execute a workflow graph"""
        state = initial_state.copy()
        nodes = graph.get("nodes", {})
        edges = graph.get("edges", {})
        conditional_edges = graph.get("conditional_edges", {})
        loops = graph.get("loops", {})
        
        # Find start node
        current_node = "start"
        visited = set()
        max_iterations = 100  # Prevent infinite loops
        iteration = 0
        
        while current_node and iteration < max_iterations:
            iteration += 1
            
            # Execute current node
            if current_node in nodes:
                node_config = nodes[current_node]
                tool_name = node_config.get("tool")
                
                if tool_name in self.tools:
                    # Execute tool
                    state = await self.tools[tool_name](state)
                    
                    # Call progress callback
                    if progress_callback:
                        await progress_callback(current_node, state)
                    
                    # Small delay to simulate processing
                    await asyncio.sleep(0.1)
            
            # Determine next node
            next_node = None
            
            # Check loop conditions
            if current_node in loops:
                loop_config = loops[current_node]
                condition_key = loop_config.get("condition_key")
                condition_value = loop_config.get("condition_value")
                operator = loop_config.get("operator", ">=")
                
                state_value = state.get(condition_key, 0)
                
                should_continue = False
                if operator == ">=":
                    should_continue = state_value >= condition_value
                elif operator == "<=":
                    should_continue = state_value <= condition_value
                elif operator == "==":
                    should_continue = state_value == condition_value
                
                if not should_continue:
                    next_node = loop_config.get("loop_to")
                else:
                    next_node = edges.get(current_node)
            
            # Check conditional edges
            elif current_node in conditional_edges:
                condition_config = conditional_edges[current_node]
                condition_key = condition_config.get("condition_key")
                condition_value = condition_config.get("condition_value")
                operator = condition_config.get("operator", ">=")
                
                state_value = state.get(condition_key, 0)
                
                condition_met = False
                if operator == ">=":
                    condition_met = state_value >= condition_value
                elif operator == "<=":
                    condition_met = state_value <= condition_value
                elif operator == "==":
                    condition_met = state_value == condition_value
                
                if condition_met:
                    next_node = condition_config.get("true_edge")
                else:
                    next_node = condition_config.get("false_edge")
            
            # Regular edge
            else:
                next_node = edges.get(current_node)
            
            # Move to next node
            if next_node and next_node != current_node:
                visited.add(current_node)
                current_node = next_node
            else:
                break
        
        state["iterations"] = iteration
        return state
