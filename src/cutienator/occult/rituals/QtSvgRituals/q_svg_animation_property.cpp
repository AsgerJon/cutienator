//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgcssproperties_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtSvg/qtsvgglobal.h>
#include <QtSvg/6.12.0/QtSvg/private/qtsvgglobal_p.h>
#if QT_CONFIG(cssparser)
#include <QtSvg/6.12.0/QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/6.12.0/QtSvg/private/qsvgcssproperties_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  QSvgAnimationProperty::~QSvgAnimationProperty()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSvgAnimationPropertyD1Ev(QSvgAnimationProperty *self) {
  delete self;
}

//  QList<QSvgAnimationProperty>::QList()
extern "C" Q_DECL_EXPORT
QList<QSvgAnimationProperty> *ritual_list_make_QSvgAnimationProperty() {
  return new QList<QSvgAnimationProperty>();
}

//  void QList<QSvgAnimationProperty>::append(const QSvgAnimationProperty
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSvgAnimationProperty(
    QList<QSvgAnimationProperty> *self,
    const QSvgAnimationProperty *element) {
  self->append(*element);
}

//  qsizetype QList<QSvgAnimationProperty>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSvgAnimationProperty(
    const QList<QSvgAnimationProperty> *self) {
  return self->size();
}

//  const QSvgAnimationProperty &QList<QSvgAnimationProperty>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QSvgAnimationProperty *ritual_list_at_QSvgAnimationProperty(
    const QList<QSvgAnimationProperty> *self,
    long long index) {
  return new QSvgAnimationProperty(self->at(index));
}

//  QList<QSvgAnimationProperty>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSvgAnimationProperty(
    QList<QSvgAnimationProperty> *self) {
  delete self;
}

#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(cssparser)
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>

//  QSvgAnimationProperty::QSvgAnimationProperty()
extern "C" Q_DECL_EXPORT
QSvgAnimationProperty *ritual_ZN21QSvgAnimationPropertyC1Ev() {
  return new QSvgAnimationProperty();
}

//  QSvgAnimationProperty::QSvgAnimationProperty(const QSvgAnimationProperty
//      &other)
extern "C" Q_DECL_EXPORT
QSvgAnimationProperty *ritual_ZN21QSvgAnimationPropertyC1ERKS_(
    const QSvgAnimationProperty *other) {
  return new QSvgAnimationProperty(*other);
}

//  reads the data member QStringView QSvgAnimationProperty::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QSvgAnimationProperty4name(
    QSvgAnimationProperty *self) {
  return new QString(self->name.toString());
}

//  writes the data member QStringView QSvgAnimationProperty::name
extern "C" Q_DECL_EXPORT
void ritual_set_21QSvgAnimationProperty4name(
    QSvgAnimationProperty *self,
    const QString *value) {
  self->name = QStringView(*value);
}

//  reads the data member int QSvgAnimationProperty::duration
extern "C" Q_DECL_EXPORT
int ritual_get_21QSvgAnimationProperty8duration(
    QSvgAnimationProperty *self) {
  return self->duration;
}

//  writes the data member int QSvgAnimationProperty::duration
extern "C" Q_DECL_EXPORT
void ritual_set_21QSvgAnimationProperty8duration(
    QSvgAnimationProperty *self,
    int value) {
  self->duration = value;
}

//  reads the data member int QSvgAnimationProperty::delay
extern "C" Q_DECL_EXPORT
int ritual_get_21QSvgAnimationProperty5delay(QSvgAnimationProperty *self) {
  return self->delay;
}

//  writes the data member int QSvgAnimationProperty::delay
extern "C" Q_DECL_EXPORT
void ritual_set_21QSvgAnimationProperty5delay(
    QSvgAnimationProperty *self,
    int value) {
  self->delay = value;
}

//  reads the data member int QSvgAnimationProperty::iteration
extern "C" Q_DECL_EXPORT
int ritual_get_21QSvgAnimationProperty9iteration(
    QSvgAnimationProperty *self) {
  return self->iteration;
}

//  writes the data member int QSvgAnimationProperty::iteration
extern "C" Q_DECL_EXPORT
void ritual_set_21QSvgAnimationProperty9iteration(
    QSvgAnimationProperty *self,
    int value) {
  self->iteration = value;
}

//  reads the data member QSvgCssValues::EasingFunction
//      QSvgAnimationProperty::easingFunction
extern "C" Q_DECL_EXPORT
QSvgCssValues::EasingFunction ritual_get_21QSvgAnimationProperty14easingFunction(
    QSvgAnimationProperty *self) {
  return self->easingFunction;
}

//  writes the data member QSvgCssValues::EasingFunction
//      QSvgAnimationProperty::easingFunction
extern "C" Q_DECL_EXPORT
void ritual_set_21QSvgAnimationProperty14easingFunction(
    QSvgAnimationProperty *self,
    QSvgCssValues::EasingFunction value) {
  self->easingFunction = value;
}

#endif  // QT_CONFIG(cssparser)
