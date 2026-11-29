//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qgridlayoutengine_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qgridlayoutengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QStretchParameter::QStretchParameter()
extern "C" Q_DECL_EXPORT
QStretchParameter *ritual_ZN17QStretchParameterC1Ev() {
  return new QStretchParameter();
}

//  QStretchParameter::~QStretchParameter()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QStretchParameterD1Ev(QStretchParameter *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QStretchParameter::QStretchParameter(const QStretchParameter &other)
extern "C" Q_DECL_EXPORT
QStretchParameter *ritual_ZN17QStretchParameterC1ERKS_(
    const QStretchParameter *other) {
  return new QStretchParameter(*other);
}

//  QList<QStretchParameter>::QList()
extern "C" Q_DECL_EXPORT
QList<QStretchParameter> *ritual_list_make_QStretchParameter() {
  return new QList<QStretchParameter>();
}

//  void QList<QStretchParameter>::append(const QStretchParameter &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QStretchParameter(
    QList<QStretchParameter> *self,
    const QStretchParameter *element) {
  self->append(*element);
}

//  qsizetype QList<QStretchParameter>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QStretchParameter(
    const QList<QStretchParameter> *self) {
  return self->size();
}

//  const QStretchParameter &QList<QStretchParameter>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QStretchParameter *ritual_list_at_QStretchParameter(
    const QList<QStretchParameter> *self,
    long long index) {
  return new QStretchParameter(self->at(index));
}

//  QList<QStretchParameter>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QStretchParameter(QList<QStretchParameter> *self) {
  delete self;
}
