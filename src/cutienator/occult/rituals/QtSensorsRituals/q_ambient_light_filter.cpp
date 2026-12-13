//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qambientlightsensor.h, Qt 6.12.0. Changes made here are lost,
//  save CuteQAmbientLightFilter, ritual_ZN19QAmbientLightFilterC1Ev and
//  ritual_take_QAmbientLightFilter, written by hand on 2026-12-12 and kept
//  by hand; see bin/dev_tooling/by_hand.txt.
#include <QtSensors/qambientlightsensor.h>
#include <QtCore/qmetatype.h>
#include <cstring>

//  A QAmbientLightFilter that Python can take functions over in. Every
//  QAmbientLightFilter Python makes is one. Each function below asks the
//  Python function handed over for it, and runs Qt's own without one.
//  Written by hand on 2026-12-12, as RitualGenerator wrote no Cute++ class
//  for QAmbientLightFilter; see bin/dev_tooling/by_hand.txt. Qt's own
//  'filter(QSensorReading *)', private, hands each reading on to
//  'filter(QAmbientLightReading *)', which takes the Python function; so
//  'take' says yes to the key of QSensorFilter's 'filter' as well, and keeps
//  nothing for it.
typedef bool (*CuteQAmbientLightFilterCall0)(
    const void *, QAmbientLightReading *, int *);
typedef void (*CuteQAmbientLightFilterCall1)(const void *, QSensor *, int *);
class CuteQAmbientLightFilter : public QAmbientLightFilter {
public:
  using QAmbientLightFilter::QAmbientLightFilter;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(
            key,
            "_ZN19QAmbientLightFilter6filterEP20QAmbientLightReading")) {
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

  //  bool QAmbientLightFilter::filter(QAmbientLightReading *reading)
  bool filter(QAmbientLightReading *reading) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAmbientLightFilterCall0 cuteCall =
          reinterpret_cast<CuteQAmbientLightFilterCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, reading, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QSensorFilter::setSensor(QSensor *sensor)
  void setSensor(QSensor *sensor) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAmbientLightFilterCall1 cuteCall =
          reinterpret_cast<CuteQAmbientLightFilterCall1>(taken[1]);
      cuteCall(this, sensor, &cuteHandled);
      if (cuteHandled) return;
    }
    QSensorFilter::setSensor(sensor);
  }
};

//  bool QAmbientLightFilter::filter(QAmbientLightReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QAmbientLightFilter6filterEP20QAmbientLightReading(
    QAmbientLightFilter *self,
    QAmbientLightReading *reading) {
  return self->filter(reading);
}

//  bool QAmbientLightFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QAmbientLightFilter6filterEP14QSensorReading(
    QAmbientLightFilter *self,
    QSensorReading *reading) {
  return static_cast<QSensorFilter *>(self)->filter(reading);
}

//  QAmbientLightFilter::QAmbientLightFilter(), the constructor the compiler
//  writes itself; written by hand on 2026-12-12: every QAmbientLightFilter
//  Python makes is a CuteQAmbientLightFilter
extern "C" Q_DECL_EXPORT
QAmbientLightFilter *ritual_ZN19QAmbientLightFilterC1Ev() {
  return new CuteQAmbientLightFilter();
}

//  a Python function taken by a CuteQAmbientLightFilter, for the function
//  named by the key; written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_take_QAmbientLightFilter(
    QAmbientLightFilter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAmbientLightFilter *>(self)->take(key, call);
}

//  the QMetaType of QAmbientLightFilter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAmbientLightFilter() {
  return new QMetaType(QMetaType::fromType<QAmbientLightFilter>());
}
