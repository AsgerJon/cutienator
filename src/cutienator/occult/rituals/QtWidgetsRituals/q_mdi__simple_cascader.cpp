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

//  void QMdi::SimpleCascader::rearrange(QList<QWidget *> &widgets, const
//      QRect &domain) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK4QMdi14SimpleCascader9rearrangeER5QListIP7QWidgetERK5QRect(
    const QMdi::SimpleCascader *self,
    QList<QWidget *> *widgets,
    const QRect *domain) {
  self->rearrange(*widgets, *domain);
}

//  Type QMdi::SimpleCascader::type() const
extern "C" Q_DECL_EXPORT
QMdi::Rearranger::Type ritual_ZNK4QMdi14SimpleCascader4typeEv(
    const QMdi::SimpleCascader *self) {
  return self->type();
}

//  QMdi::SimpleCascader::~SimpleCascader()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QMdi14SimpleCascaderD1Ev(QMdi::SimpleCascader *self) {
  delete self;
}

//  Type QMdi::SimpleCascader::type() const
extern "C" Q_DECL_EXPORT
QMdi::Rearranger::Type ritual_own_ZNK4QMdi14SimpleCascader4typeEv(
    const QMdi::SimpleCascader *self) {
  return self->QMdi::SimpleCascader::type();
}

#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(mdiarea)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)

//  QMdi::SimpleCascader::SimpleCascader()
extern "C" Q_DECL_EXPORT
QMdi::SimpleCascader *ritual_ZN4QMdi14SimpleCascaderC1Ev() {
  return new QMdi::SimpleCascader();
}

//  QMdi::SimpleCascader::SimpleCascader(const QMdi::SimpleCascader &other)
extern "C" Q_DECL_EXPORT
QMdi::SimpleCascader *ritual_ZN4QMdi14SimpleCascaderC1ERKS0_(
    const QMdi::SimpleCascader *other) {
  return new QMdi::SimpleCascader(*other);
}

#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(mdiarea)
