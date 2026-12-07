//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qlineedit_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qlineedit_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QLineEditPrivate::SideWidgetEntry::SideWidgetEntry(QWidget *w, QAction
//      *a, int _flags)
extern "C" Q_DECL_EXPORT
QLineEditPrivate::SideWidgetEntry *ritual_ZN16QLineEditPrivate15SideWidgetEntryC1EP7QWidgetP7QActioni(
    QWidget *w,
    QAction *a,
    int _flags) {
  return new QLineEditPrivate::SideWidgetEntry(w, a, _flags);
}

//  QLineEditPrivate::SideWidgetEntry::~SideWidgetEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QLineEditPrivate15SideWidgetEntryD1Ev(
    QLineEditPrivate::SideWidgetEntry *self) {
  delete self;
}

#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(lineedit)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)

//  QLineEditPrivate::SideWidgetEntry::SideWidgetEntry(const
//      QLineEditPrivate::SideWidgetEntry &other)
extern "C" Q_DECL_EXPORT
QLineEditPrivate::SideWidgetEntry *ritual_ZN16QLineEditPrivate15SideWidgetEntryC1ERKS0_(
    const QLineEditPrivate::SideWidgetEntry *other) {
  return new QLineEditPrivate::SideWidgetEntry(*other);
}

//  reads the data member QWidget * QLineEditPrivate::SideWidgetEntry::widget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_16QLineEditPrivate15SideWidgetEntry6widget(
    QLineEditPrivate::SideWidgetEntry *self) {
  return self->widget;
}

//  writes the data member QWidget *
//      QLineEditPrivate::SideWidgetEntry::widget
extern "C" Q_DECL_EXPORT
void ritual_set_16QLineEditPrivate15SideWidgetEntry6widget(
    QLineEditPrivate::SideWidgetEntry *self,
    QWidget *value) {
  self->widget = value;
}

//  reads the data member QAction * QLineEditPrivate::SideWidgetEntry::action
extern "C" Q_DECL_EXPORT
QAction *ritual_get_16QLineEditPrivate15SideWidgetEntry6action(
    QLineEditPrivate::SideWidgetEntry *self) {
  return self->action;
}

//  writes the data member QAction *
//      QLineEditPrivate::SideWidgetEntry::action
extern "C" Q_DECL_EXPORT
void ritual_set_16QLineEditPrivate15SideWidgetEntry6action(
    QLineEditPrivate::SideWidgetEntry *self,
    QAction *value) {
  self->action = value;
}

//  reads the data member int QLineEditPrivate::SideWidgetEntry::flags
extern "C" Q_DECL_EXPORT
int ritual_get_16QLineEditPrivate15SideWidgetEntry5flags(
    QLineEditPrivate::SideWidgetEntry *self) {
  return self->flags;
}

//  writes the data member int QLineEditPrivate::SideWidgetEntry::flags
extern "C" Q_DECL_EXPORT
void ritual_set_16QLineEditPrivate15SideWidgetEntry5flags(
    QLineEditPrivate::SideWidgetEntry *self,
    int value) {
  self->flags = value;
}

#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(lineedit)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)

//  the QMetaType of QLineEditPrivate::SideWidgetEntry, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLineEditPrivate_SideWidgetEntry() {
  return new QMetaType(QMetaType::fromType<QLineEditPrivate::SideWidgetEntry>());
}

#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(lineedit)
