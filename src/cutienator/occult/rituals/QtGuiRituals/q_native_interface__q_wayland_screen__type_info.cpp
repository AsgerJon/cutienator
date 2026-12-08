//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qscreen_platform.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(wayland) || defined(Q_QDOC)
#include <QtGui/qscreen.h>
#include <QtCore/qmetatype.h>

//  QNativeInterface::QWaylandScreen::TypeInfo::TypeInfo()
extern "C" Q_DECL_EXPORT
QNativeInterface::QWaylandScreen::TypeInfo *ritual_ZN16QNativeInterface14QWaylandScreen8TypeInfoC1Ev() {
  return new QNativeInterface::QWaylandScreen::TypeInfo();
}

//  QNativeInterface::QWaylandScreen::TypeInfo::TypeInfo(const
//      QNativeInterface::QWaylandScreen::TypeInfo &other)
extern "C" Q_DECL_EXPORT
QNativeInterface::QWaylandScreen::TypeInfo *ritual_ZN16QNativeInterface14QWaylandScreen8TypeInfoC1ERKS1_(
    const QNativeInterface::QWaylandScreen::TypeInfo *other) {
  return new QNativeInterface::QWaylandScreen::TypeInfo(*other);
}

//  QNativeInterface::QWaylandScreen::TypeInfo::~TypeInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNativeInterface14QWaylandScreen8TypeInfoD1Ev(
    QNativeInterface::QWaylandScreen::TypeInfo *self) {
  delete self;
}

//  the QMetaType of QNativeInterface::QWaylandScreen::TypeInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNativeInterface_QWaylandScreen_TypeInfo() {
  return new QMetaType(QMetaType::fromType<QNativeInterface::QWaylandScreen::TypeInfo>());
}

#endif  // QT_CONFIG(wayland) || defined(Q_QDOC)
