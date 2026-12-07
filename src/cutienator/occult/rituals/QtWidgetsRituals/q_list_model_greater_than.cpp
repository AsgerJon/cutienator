//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qlistwidget_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qlistwidget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QListModelGreaterThan::operator()(QListWidgetItem *i1,
//      QListWidgetItem *i2) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QListModelGreaterThanclEP15QListWidgetItemS1_(
    const QListModelGreaterThan *self,
    QListWidgetItem *i1,
    QListWidgetItem *i2) {
  return self->operator()(i1, i2);
}

//  QListModelGreaterThan::~QListModelGreaterThan()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QListModelGreaterThanD1Ev(QListModelGreaterThan *self) {
  delete self;
}

#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(listwidget)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)

//  QListModelGreaterThan::QListModelGreaterThan()
extern "C" Q_DECL_EXPORT
QListModelGreaterThan *ritual_ZN21QListModelGreaterThanC1Ev() {
  return new QListModelGreaterThan();
}

//  QListModelGreaterThan::QListModelGreaterThan(const QListModelGreaterThan
//      &other)
extern "C" Q_DECL_EXPORT
QListModelGreaterThan *ritual_ZN21QListModelGreaterThanC1ERKS_(
    const QListModelGreaterThan *other) {
  return new QListModelGreaterThan(*other);
}

#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(listwidget)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)

//  the QMetaType of QListModelGreaterThan, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QListModelGreaterThan() {
  return new QMetaType(QMetaType::fromType<QListModelGreaterThan>());
}

#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(listwidget)
