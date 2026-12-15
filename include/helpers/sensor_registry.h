#pragma once

#include <Arduino.h>
#include <map>
#include <set>
#include "peripherals/sensors/sensor.h"

class SensorRegistry {
private:
    std::map<String, Sensor*> sensors;
    std::set<String> missingSensors;  // known sensors not detected at boot
    String lastErrorSensor;           // sensor type of the last failed read

    float readSensorInternal(const String& sensorType, const String& measurement);

public:
    SensorRegistry() = default;
    ~SensorRegistry() = default;
    
    // Register an external sensor instance
    void registerSensor(const String& sensorType, Sensor* sensor);
    
    // Read a value from a sensor (creates sensor on-demand)
    float readSensor(const String& sensorType, const String& measurement);
    
    // Check if a sensor type is registered
    bool hasSensor(const String& sensorType) const;
    
    // Get a list of all registered sensor types
    std::vector<String> getRegisteredSensors() const;
    
    // Get supported measurements for a specific sensor
    std::vector<String> getSupportedMeasurements(const String& sensorType) const;

    // Poll all registered sensors (call their poll hook)
    void pollSensors();

    // Mark a known sensor as missing (not detected at boot)
    void markMissing(const String& sensorType);

    // Sensor type of the last read that returned an error code
    String getLastErrorSensor() const { return lastErrorSensor; }
};

// Simple, user-facing (German) name for a sensor type, e.g. "bme680" -> "Umweltsensor".
// Returns an empty string for unknown sensor types.
String getSensorDisplayName(const String& sensorType);

extern SensorRegistry sensorRegistry;
