//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeorouteparserosrmv5_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeorouteparserosrmv5_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qjsonobject.h>
#include <cstring>

//  A QGeoRouteParserOsrmV5Extension that Python can take functions over in. Every QGeoRouteParserOsrmV5Extension
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQGeoRouteParserOsrmV5ExtensionCall0)(const void *, QUrlQuery *, int *);
typedef void (*CuteQGeoRouteParserOsrmV5ExtensionCall1)(const void *, QGeoRouteSegment *, const QJsonObject *, const QJsonObject *, int *);
class CuteQGeoRouteParserOsrmV5Extension : public QGeoRouteParserOsrmV5Extension {
public:
  using QGeoRouteParserOsrmV5Extension::QGeoRouteParserOsrmV5Extension;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK30QGeoRouteParserOsrmV5Extension11updateQueryER9QUrlQuery")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK30QGeoRouteParserOsrmV5Extension13updateSegmentER16QGeoRouteSegmentRK11QJsonObjectS4_")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  void QGeoRouteParserOsrmV5Extension::updateQuery(QUrlQuery &query)
  //      const
  void updateQuery(QUrlQuery &query) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGeoRouteParserOsrmV5ExtensionCall0 cuteCall = reinterpret_cast<CuteQGeoRouteParserOsrmV5ExtensionCall0>(taken[0]);
      cuteCall(this, &query, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QGeoRouteParserOsrmV5Extension::updateSegment(QGeoRouteSegment
  //      &segment, const QJsonObject &step, const QJsonObject &maneuver)
  //      const
  void updateSegment(
      QGeoRouteSegment &segment,
      const QJsonObject &step,
      const QJsonObject &maneuver) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQGeoRouteParserOsrmV5ExtensionCall1 cuteCall = reinterpret_cast<CuteQGeoRouteParserOsrmV5ExtensionCall1>(taken[1]);
      cuteCall(this, &segment, &step, &maneuver, &cuteHandled);
      if (cuteHandled) return;
    }
  }
};

//  QGeoRouteParserOsrmV5Extension::~QGeoRouteParserOsrmV5Extension()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QGeoRouteParserOsrmV5ExtensionD1Ev(
    QGeoRouteParserOsrmV5Extension *self) {
  delete self;
}

//  void QGeoRouteParserOsrmV5Extension::updateQuery(QUrlQuery &query) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK30QGeoRouteParserOsrmV5Extension11updateQueryER9QUrlQuery(
    const QGeoRouteParserOsrmV5Extension *self,
    QUrlQuery *query) {
  self->updateQuery(*query);
}

//  void QGeoRouteParserOsrmV5Extension::updateSegment(QGeoRouteSegment
//      &segment, const QJsonObject &step, const QJsonObject &maneuver) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK30QGeoRouteParserOsrmV5Extension13updateSegmentER16QGeoRouteSegmentRK11QJsonObjectS4_(
    const QGeoRouteParserOsrmV5Extension *self,
    QGeoRouteSegment *segment,
    const QJsonObject *step,
    const QJsonObject *maneuver) {
  self->updateSegment(*segment, *step, *maneuver);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QGeoRouteParserOsrmV5Extension::QGeoRouteParserOsrmV5Extension()
extern "C" Q_DECL_EXPORT
QGeoRouteParserOsrmV5Extension *ritual_ZN30QGeoRouteParserOsrmV5ExtensionC1Ev() {
  return new CuteQGeoRouteParserOsrmV5Extension();
}

//  a Python function taken by a CuteQGeoRouteParserOsrmV5Extension, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGeoRouteParserOsrmV5Extension(
    QGeoRouteParserOsrmV5Extension *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGeoRouteParserOsrmV5Extension *>(self)->take(key, call);
}

//  the QMetaType of QGeoRouteParserOsrmV5Extension, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoRouteParserOsrmV5Extension() {
  return new QMetaType(QMetaType::fromType<QGeoRouteParserOsrmV5Extension>());
}
