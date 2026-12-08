//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktableview_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_tableview)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktableview_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickTableViewPrivate::SectionData::~SectionData()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate11SectionDataD1Ev(
    QQuickTableViewPrivate::SectionData *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_tableview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_tableview)

//  QQuickTableViewPrivate::SectionData::SectionData()
extern "C" Q_DECL_EXPORT
QQuickTableViewPrivate::SectionData *ritual_ZN22QQuickTableViewPrivate11SectionDataC1Ev() {
  return new QQuickTableViewPrivate::SectionData();
}

//  QQuickTableViewPrivate::SectionData::SectionData(const
//      QQuickTableViewPrivate::SectionData &other)
extern "C" Q_DECL_EXPORT
QQuickTableViewPrivate::SectionData *ritual_ZN22QQuickTableViewPrivate11SectionDataC1ERKS0_(
    const QQuickTableViewPrivate::SectionData *other) {
  return new QQuickTableViewPrivate::SectionData(*other);
}

//  reads the data member int QQuickTableViewPrivate::SectionData::index
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickTableViewPrivate11SectionData5index(
    QQuickTableViewPrivate::SectionData *self) {
  return self->index;
}

//  writes the data member int QQuickTableViewPrivate::SectionData::index
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate11SectionData5index(
    QQuickTableViewPrivate::SectionData *self,
    int value) {
  self->index = value;
}

//  reads the data member int QQuickTableViewPrivate::SectionData::prevIndex
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickTableViewPrivate11SectionData9prevIndex(
    QQuickTableViewPrivate::SectionData *self) {
  return self->prevIndex;
}

//  writes the data member int QQuickTableViewPrivate::SectionData::prevIndex
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate11SectionData9prevIndex(
    QQuickTableViewPrivate::SectionData *self,
    int value) {
  self->prevIndex = value;
}

#endif  // QT_CONFIG(quick_tableview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_tableview)

//  the QMetaType of QQuickTableViewPrivate::SectionData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTableViewPrivate_SectionData() {
  return new QMetaType(QMetaType::fromType<QQuickTableViewPrivate::SectionData>());
}

#endif  // QT_CONFIG(quick_tableview)
