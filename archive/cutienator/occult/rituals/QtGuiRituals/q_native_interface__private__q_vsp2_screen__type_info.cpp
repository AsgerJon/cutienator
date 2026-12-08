//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformscreen_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vsp2) || defined(Q_QDOC)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformscreen_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QNativeInterface::Private::QVsp2Screen::TypeInfo::TypeInfo()
extern "C" Q_DECL_EXPORT
QNativeInterface::Private::QVsp2Screen::TypeInfo *ritual_ZN16QNativeInterface7Private11QVsp2Screen8TypeInfoC1Ev() {
  return new QNativeInterface::Private::QVsp2Screen::TypeInfo();
}

#endif  // QT_CONFIG(vsp2) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(vsp2) || defined(Q_QDOC)

//  QNativeInterface::Private::QVsp2Screen::TypeInfo::~TypeInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNativeInterface7Private11QVsp2Screen8TypeInfoD1Ev(
    QNativeInterface::Private::QVsp2Screen::TypeInfo *self) {
  delete self;
}

#endif  // QT_CONFIG(vsp2) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vsp2) || defined(Q_QDOC)

//  the QMetaType of QNativeInterface::Private::QVsp2Screen::TypeInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNativeInterface_Private_QVsp2Screen_TypeInfo() {
  return new QMetaType(QMetaType::fromType<QNativeInterface::Private::QVsp2Screen::TypeInfo>());
}

#endif  // QT_CONFIG(vsp2) || defined(Q_QDOC)
