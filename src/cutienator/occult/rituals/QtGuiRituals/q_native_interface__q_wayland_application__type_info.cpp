//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qguiapplication_platform.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(wayland) || defined(Q_QDOC)
#include <QtGui/qguiapplication.h>
#include <QtCore/qmetatype.h>

//  QNativeInterface::QWaylandApplication::TypeInfo::TypeInfo()
extern "C" Q_DECL_EXPORT
QNativeInterface::QWaylandApplication::TypeInfo *ritual_ZN16QNativeInterface19QWaylandApplication8TypeInfoC1Ev() {
  return new QNativeInterface::QWaylandApplication::TypeInfo();
}

//  QNativeInterface::QWaylandApplication::TypeInfo::TypeInfo(const
//      QNativeInterface::QWaylandApplication::TypeInfo &other)
extern "C" Q_DECL_EXPORT
QNativeInterface::QWaylandApplication::TypeInfo *ritual_ZN16QNativeInterface19QWaylandApplication8TypeInfoC1ERKS1_(
    const QNativeInterface::QWaylandApplication::TypeInfo *other) {
  return new QNativeInterface::QWaylandApplication::TypeInfo(*other);
}

//  QNativeInterface::QWaylandApplication::TypeInfo::~TypeInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNativeInterface19QWaylandApplication8TypeInfoD1Ev(
    QNativeInterface::QWaylandApplication::TypeInfo *self) {
  delete self;
}

//  the QMetaType of QNativeInterface::QWaylandApplication::TypeInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNativeInterface_QWaylandApplication_TypeInfo() {
  return new QMetaType(QMetaType::fromType<QNativeInterface::QWaylandApplication::TypeInfo>());
}

#endif  // QT_CONFIG(wayland) || defined(Q_QDOC)
