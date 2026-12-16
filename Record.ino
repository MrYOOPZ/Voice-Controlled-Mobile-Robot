/*
Mr. YOOPZ Project
This file is for recording our voice, "Recor.INO"
The Saving Recording.py file is to receive the recording and save it to your folder
*/

#include <Arduino.h>
#include <driver/i2s.h>

#define I2S_WS   1
#define I2S_SCK  2
#define I2S_SD   3
#define I2S_PORT I2S_NUM_0



void initI2S() {
  i2s_config_t i2s_config = {
    .mode = (i2s_mode_t)(I2S_MODE_MASTER | I2S_MODE_RX),
    .sample_rate = 16000,
    .bits_per_sample = I2S_BITS_PER_SAMPLE_16BIT,
    .channel_format = I2S_CHANNEL_FMT_ONLY_LEFT,
    .communication_format = I2S_COMM_FORMAT_STAND_I2S,
    .intr_alloc_flags = ESP_INTR_FLAG_LEVEL1,
    .dma_buf_count = 8,
    .dma_buf_len = 64,
    .use_apll = false
  };

  i2s_pin_config_t pin_config = {
    .bck_io_num = I2S_SCK,
    .ws_io_num = I2S_WS,
    .data_out_num = I2S_PIN_NO_CHANGE,
    .data_in_num = I2S_SD
  };

  i2s_driver_install(I2S_PORT, &i2s_config, 0, NULL);
  i2s_set_pin(I2S_PORT, &pin_config);
}

void setup() {
  Serial.begin(115200);
  initI2S();
}

void loop() {

  size_t bytesRead = 0;
  int16_t buffer[128];

  esp_err_t result = i2s_read(I2S_PORT, &buffer, sizeof(buffer), &bytesRead, pdMS_TO_TICKS(10));
  
  if (result == ESP_OK && bytesRead > 0) {
    int samples = bytesRead / sizeof(int16_t);
    for (int i = 0; i < samples; i++) {
      int32_t val = buffer[i] + 800; 
      if (val > 32767) val = 32767;
      if (val < -32768) val = -32768;

      buffer[i] = (int16_t)val;
    }
    Serial.write((uint8_t*)buffer, bytesRead);
  }

  vTaskDelay(1 / portTICK_PERIOD_MS); 
}