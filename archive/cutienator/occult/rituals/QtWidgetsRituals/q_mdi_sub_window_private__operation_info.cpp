//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qmdisubwindow_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qmdisubwindow_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QMdiSubWindowPrivate::OperationInfo::OperationInfo(uint changeFlags,
//      Qt::CursorShape cursorShape, bool hover)
extern "C" Q_DECL_EXPORT
QMdiSubWindowPrivate::OperationInfo *ritual_ZN20QMdiSubWindowPrivate13OperationInfoC1EjN2Qt11CursorShapeEb(
    uint changeFlags,
    Qt::CursorShape cursorShape,
    bool hover) {
  return new QMdiSubWindowPrivate::OperationInfo(
      changeFlags,
      cursorShape,
      hover);
}

//  QMdiSubWindowPrivate::OperationInfo::~OperationInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMdiSubWindowPrivate13OperationInfoD1Ev(
    QMdiSubWindowPrivate::OperationInfo *self) {
  delete self;
}

#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(mdiarea)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
#include <QtGui/qregion.h>

//  QMdiSubWindowPrivate::OperationInfo::OperationInfo(const
//      QMdiSubWindowPrivate::OperationInfo &other)
extern "C" Q_DECL_EXPORT
QMdiSubWindowPrivate::OperationInfo *ritual_ZN20QMdiSubWindowPrivate13OperationInfoC1ERKS0_(
    const QMdiSubWindowPrivate::OperationInfo *other) {
  return new QMdiSubWindowPrivate::OperationInfo(*other);
}

//  reads the data member uint
//      QMdiSubWindowPrivate::OperationInfo::changeFlags
extern "C" Q_DECL_EXPORT
uint ritual_get_20QMdiSubWindowPrivate13OperationInfo11changeFlags(
    QMdiSubWindowPrivate::OperationInfo *self) {
  return self->changeFlags;
}

//  writes the data member uint
//      QMdiSubWindowPrivate::OperationInfo::changeFlags
extern "C" Q_DECL_EXPORT
void ritual_set_20QMdiSubWindowPrivate13OperationInfo11changeFlags(
    QMdiSubWindowPrivate::OperationInfo *self,
    uint value) {
  self->changeFlags = value;
}

//  reads the data member Qt::CursorShape
//      QMdiSubWindowPrivate::OperationInfo::cursorShape
extern "C" Q_DECL_EXPORT
Qt::CursorShape ritual_get_20QMdiSubWindowPrivate13OperationInfo11cursorShape(
    QMdiSubWindowPrivate::OperationInfo *self) {
  return self->cursorShape;
}

//  writes the data member Qt::CursorShape
//      QMdiSubWindowPrivate::OperationInfo::cursorShape
extern "C" Q_DECL_EXPORT
void ritual_set_20QMdiSubWindowPrivate13OperationInfo11cursorShape(
    QMdiSubWindowPrivate::OperationInfo *self,
    Qt::CursorShape value) {
  self->cursorShape = value;
}

//  reads the data member QRegion QMdiSubWindowPrivate::OperationInfo::region
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_20QMdiSubWindowPrivate13OperationInfo6region(
    QMdiSubWindowPrivate::OperationInfo *self) {
  return &self->region;
}

//  writes the data member QRegion
//      QMdiSubWindowPrivate::OperationInfo::region
extern "C" Q_DECL_EXPORT
void ritual_set_20QMdiSubWindowPrivate13OperationInfo6region(
    QMdiSubWindowPrivate::OperationInfo *self,
    const QRegion *value) {
  self->region = *value;
}

//  reads the data member bool QMdiSubWindowPrivate::OperationInfo::hover
extern "C" Q_DECL_EXPORT
bool ritual_get_20QMdiSubWindowPrivate13OperationInfo5hover(
    QMdiSubWindowPrivate::OperationInfo *self) {
  return self->hover;
}

//  writes the data member bool QMdiSubWindowPrivate::OperationInfo::hover
extern "C" Q_DECL_EXPORT
void ritual_set_20QMdiSubWindowPrivate13OperationInfo5hover(
    QMdiSubWindowPrivate::OperationInfo *self,
    bool value) {
  self->hover = value;
}

#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(mdiarea)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)

//  the QMetaType of QMdiSubWindowPrivate::OperationInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMdiSubWindowPrivate_OperationInfo() {
  return new QMetaType(QMetaType::fromType<QMdiSubWindowPrivate::OperationInfo>());
}

#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(mdiarea)
