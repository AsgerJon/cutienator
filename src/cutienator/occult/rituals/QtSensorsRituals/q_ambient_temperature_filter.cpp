//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qambienttemperaturesensor.h, Qt 6.12.0. Changes made here are
//  lost, save CuteQAmbientTemperatureFilter,
//  ritual_ZN25QAmbientTemperatureFilterC1Ev and
//  ritual_take_QAmbientTemperatureFilter, written by hand on 2026-12-12 and
//  kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtSensors/qambienttemperaturesensor.h>
#include <QtCore/qmetatype.h>
#include <cstring>

//  A QAmbientTemperatureFilter that Python can take functions over in. Every
//  QAmbientTemperatureFilter Python makes is one. Each function below asks
//  the Python function handed over for it, and runs Qt's own without one.
//  Written by hand on 2026-12-12, as RitualGenerator wrote no Cute++ class
//  for QAmbientTemperatureFilter; see bin/dev_tooling/by_hand.txt. Qt's own
//  'filter(QSensorReading *)', private, hands each reading on to
//  'filter(QAmbientTemperatureReading *)', which takes the Python function;
//  so 'take' says yes to the key of QSensorFilter's 'filter' as well, and
//  keeps nothing for it.
typedef bool (*CuteQAmbientTemperatureFilterCall0)(
    const void *, QAmbientTemperatureReading *, int *);
typedef void (*CuteQAmbientTemperatureFilterCall1)(
    const void *, QSensor *, int *);
class CuteQAmbientTemperatureFilter : public QAmbientTemperatureFilter {
public:
  using QAmbientTemperatureFilter::QAmbientTemperatureFilter;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(
            key,
            "_ZN25QAmbientTemperatureFilter6filter"
            "EP26QAmbientTemperatureReading")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QSensorFilter9setSensorEP7QSensor")) {
      taken[1] = call;
      return true;
    }
    //  Qt's own private override hands the reading on to the
    //  function above.
    if (!std::strcmp(key, "_ZN13QSensorFilter6filterEP14QSensorReading"))
      return true;
    return false;
  }

  //  bool QAmbientTemperatureFilter::filter(QAmbientTemperatureReading
  //      *reading)
  bool filter(QAmbientTemperatureReading *reading) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAmbientTemperatureFilterCall0 cuteCall =
          reinterpret_cast<CuteQAmbientTemperatureFilterCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, reading, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QSensorFilter::setSensor(QSensor *sensor)
  void setSensor(QSensor *sensor) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAmbientTemperatureFilterCall1 cuteCall =
          reinterpret_cast<CuteQAmbientTemperatureFilterCall1>(taken[1]);
      cuteCall(this, sensor, &cuteHandled);
      if (cuteHandled) return;
    }
    QSensorFilter::setSensor(sensor);
  }
};

//  bool QAmbientTemperatureFilter::filter(QAmbientTemperatureReading
//      *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN25QAmbientTemperatureFilter6filterEP26QAmbientTemperatureReading(
    QAmbientTemperatureFilter *self,
    QAmbientTemperatureReading *reading) {
  return self->filter(reading);
}

//  bool QAmbientTemperatureFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN25QAmbientTemperatureFilter6filterEP14QSensorReading(
    QAmbientTemperatureFilter *self,
    QSensorReading *reading) {
  return static_cast<QSensorFilter *>(self)->filter(reading);
}

//  QAmbientTemperatureFilter::QAmbientTemperatureFilter(), the constructor
//  the compiler writes itself; written by hand on 2026-12-12: every
//  QAmbientTemperatureFilter Python makes is a CuteQAmbientTemperatureFilter
extern "C" Q_DECL_EXPORT
QAmbientTemperatureFilter *ritual_ZN25QAmbientTemperatureFilterC1Ev() {
  return new CuteQAmbientTemperatureFilter();
}

//  a Python function taken by a CuteQAmbientTemperatureFilter, for the
//  function named by the key; written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_take_QAmbientTemperatureFilter(
    QAmbientTemperatureFilter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAmbientTemperatureFilter *>(self)->take(key, call);
}

//  the QMetaType of QAmbientTemperatureFilter, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAmbientTemperatureFilter() {
  return new QMetaType(QMetaType::fromType<QAmbientTemperatureFilter>());
}
