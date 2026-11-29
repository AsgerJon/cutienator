//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qmdiarea_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qmdiarea_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>

//  void QMdi::IconTiler::rearrange(QList<QWidget *> &widgets, const QRect
//      &domain) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK4QMdi9IconTiler9rearrangeER5QListIP7QWidgetERK5QRect(
    const QMdi::IconTiler *self,
    QList<QWidget *> *widgets,
    const QRect *domain) {
  self->rearrange(*widgets, *domain);
}

//  Type QMdi::IconTiler::type() const
extern "C" Q_DECL_EXPORT
QMdi::Rearranger::Type ritual_ZNK4QMdi9IconTiler4typeEv(
    const QMdi::IconTiler *self) {
  return self->type();
}

//  QMdi::IconTiler::~IconTiler()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QMdi9IconTilerD1Ev(QMdi::IconTiler *self) {
  delete self;
}

//  Type QMdi::IconTiler::type() const
extern "C" Q_DECL_EXPORT
QMdi::Rearranger::Type ritual_own_ZNK4QMdi9IconTiler4typeEv(
    const QMdi::IconTiler *self) {
  return self->QMdi::IconTiler::type();
}

#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(mdiarea)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)

//  QMdi::IconTiler::IconTiler()
extern "C" Q_DECL_EXPORT
QMdi::IconTiler *ritual_ZN4QMdi9IconTilerC1Ev() {
  return new QMdi::IconTiler();
}

//  QMdi::IconTiler::IconTiler(const QMdi::IconTiler &other)
extern "C" Q_DECL_EXPORT
QMdi::IconTiler *ritual_ZN4QMdi9IconTilerC1ERKS0_(
    const QMdi::IconTiler *other) {
  return new QMdi::IconTiler(*other);
}

#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(mdiarea)
