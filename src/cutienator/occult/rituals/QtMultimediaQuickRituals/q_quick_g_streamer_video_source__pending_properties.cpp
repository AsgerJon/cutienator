//  Written by dev_tooling.RitualGenerator from the records of QtMultimediaQu
//  ick/6.12.0/QtMultimediaQuick/private/qquickgstreamervideosource_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/qtmultimediaglobal.h>
#include <QtMultimediaQuick/qtmultimediaquickglobal.h>
#include <QtMultimediaQuick/private/qtmultimediaquickglobal_p.h>
#if QT_CONFIG(gstreamer_qt_api)
#include <QtMultimediaQuick/private/qtmultimediaquickglobal_p.h>
#include <QtMultimediaQuick/QtMultimediaQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimediaQuick/private/qquickgstreamervideosource_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickGStreamerVideoSource::PendingProperties::PendingProperties()
extern "C" Q_DECL_EXPORT
QQuickGStreamerVideoSource::PendingProperties *ritual_ZN26QQuickGStreamerVideoSource17PendingPropertiesC1Ev() {
  return new QQuickGStreamerVideoSource::PendingProperties();
}

//  reads the data member bool
//      QQuickGStreamerVideoSource::PendingProperties::active
extern "C" Q_DECL_EXPORT
bool ritual_get_26QQuickGStreamerVideoSource17PendingProperties6active(
    QQuickGStreamerVideoSource::PendingProperties *self) {
  return self->active;
}

//  writes the data member bool
//      QQuickGStreamerVideoSource::PendingProperties::active
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickGStreamerVideoSource17PendingProperties6active(
    QQuickGStreamerVideoSource::PendingProperties *self,
    bool value) {
  self->active = value;
}

#endif  // QT_CONFIG(gstreamer_qt_api)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(gstreamer_qt_api)

//  QQuickGStreamerVideoSource::PendingProperties::~PendingProperties()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickGStreamerVideoSource17PendingPropertiesD1Ev(
    QQuickGStreamerVideoSource::PendingProperties *self) {
  delete self;
}

#endif  // QT_CONFIG(gstreamer_qt_api)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(gstreamer_qt_api)

//  the QMetaType of QQuickGStreamerVideoSource::PendingProperties, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickGStreamerVideoSource_PendingProperties() {
  return new QMetaType(QMetaType::fromType<QQuickGStreamerVideoSource::PendingProperties>());
}

#endif  // QT_CONFIG(gstreamer_qt_api)
