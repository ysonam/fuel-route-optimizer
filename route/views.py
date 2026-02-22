from rest_framework.decorators import api_view
from rest_framework.response import Response
from .services.routing_service import routing_service
from .services.optimization_service import fuel_optimizer


@api_view(["POST"])
def optimize_route(request):
    start = request.data.get("start")
    end = request.data.get("end")

    if not start or not end:
        return Response({"error": "Start and end required"}, status=400)

    if start == end:
        return Response({"error": "Start and end cannot be same"}, status=400)
    

    # try:
    route_data = routing_service.get_route(start, end)
    # except Exception as e:
    #     return Response({"error": str(e)}, status=500)


    optimization = fuel_optimizer.optimize(
        route_data["geometry"],
        route_data["distance_miles"]
    )

    return Response({
        "route": {
            "distance_miles": round(route_data["distance_miles"], 2),
            "fuel_stops": optimization["fuel_stops"],
            "total_gallons_used": optimization["total_gallons_used"],
            "total_cost": optimization["total_cost"]
        }
    })