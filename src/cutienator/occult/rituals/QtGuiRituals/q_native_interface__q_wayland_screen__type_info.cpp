//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qscreen_platform.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(wayland) || defined(Q_QDOC)
#include <QtGui/qscreen.h>

//  QNativeInterface::QWaylandScreen::TypeInfo::TypeInfo()
extern "C" Q_DECL_EXPORT
QNativeInterface::QWaylandScreen::TypeInfo *ritual_ZN16QNativeInterface14QWaylandScreen8TypeInfoC1Ev() {
  return new QNativeInterface::QWaylandScreen::TypeInfo();
}

#endif  // QT_CONFIG(wayland) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(wayland) || defined(Q_QDOC)

//  QNativeInterface::QWaylandScreen::TypeInfo::~TypeInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNativeInterface14QWaylandScreen8TypeInfoD1Ev(
    QNativeInterface::QWaylandScreen::TypeInfo *self) {
  delete self;
}

#endif  // QT_CONFIG(wayland) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(wayland) || defined(Q_QDOC)

//  the QMetaType of QNativeInterface::QWaylandScreen::TypeInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNativeInterface_QWaylandScreen_TypeInfo() {
  return new QMetaType(QMetaType::fromType<QNativeInterface::QWaylandScreen::TypeInfo>());
}

#endif  // QT_CONFIG(wayland) || defined(Q_QDOC)
