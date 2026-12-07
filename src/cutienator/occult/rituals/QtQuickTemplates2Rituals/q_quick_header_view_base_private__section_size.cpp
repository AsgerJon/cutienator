//  Written by dev_tooling.RitualGenerator from the records of QtQuickTemplat
//  es2/6.12.0/QtQuickTemplates2/private/qquickheaderview_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuickTemplates2/qtquicktemplates2exports.h>
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#if QT_CONFIG(quick_tableview)
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquickheaderview_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickHeaderViewBasePrivate::SectionSize::SectionSize()
extern "C" Q_DECL_EXPORT
QQuickHeaderViewBasePrivate::SectionSize *ritual_ZN27QQuickHeaderViewBasePrivate11SectionSizeC1Ev() {
  return new QQuickHeaderViewBasePrivate::SectionSize();
}

//  reads the data member int
//      QQuickHeaderViewBasePrivate::SectionSize::section
extern "C" Q_DECL_EXPORT
int ritual_get_27QQuickHeaderViewBasePrivate11SectionSize7section(
    QQuickHeaderViewBasePrivate::SectionSize *self) {
  return self->section;
}

//  writes the data member int
//      QQuickHeaderViewBasePrivate::SectionSize::section
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickHeaderViewBasePrivate11SectionSize7section(
    QQuickHeaderViewBasePrivate::SectionSize *self,
    int value) {
  self->section = value;
}

//  reads the data member qreal
//      QQuickHeaderViewBasePrivate::SectionSize::previousSize
extern "C" Q_DECL_EXPORT
qreal ritual_get_27QQuickHeaderViewBasePrivate11SectionSize12previousSize(
    QQuickHeaderViewBasePrivate::SectionSize *self) {
  return self->previousSize;
}

//  writes the data member qreal
//      QQuickHeaderViewBasePrivate::SectionSize::previousSize
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickHeaderViewBasePrivate11SectionSize12previousSize(
    QQuickHeaderViewBasePrivate::SectionSize *self,
    qreal value) {
  self->previousSize = value;
}

#endif  // QT_CONFIG(quick_tableview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(quick_tableview)

//  QQuickHeaderViewBasePrivate::SectionSize::~SectionSize()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickHeaderViewBasePrivate11SectionSizeD1Ev(
    QQuickHeaderViewBasePrivate::SectionSize *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_tableview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_tableview)

//  the QMetaType of QQuickHeaderViewBasePrivate::SectionSize, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickHeaderViewBasePrivate_SectionSize() {
  return new QMetaType(QMetaType::fromType<QQuickHeaderViewBasePrivate::SectionSize>());
}

#endif  // QT_CONFIG(quick_tableview)
