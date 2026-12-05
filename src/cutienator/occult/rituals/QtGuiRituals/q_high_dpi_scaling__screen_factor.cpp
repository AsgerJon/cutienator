//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qhighdpiscaling_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_HIGHDPISCALING)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qhighdpiscaling_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QHighDpiScaling::ScreenFactor::ScreenFactor(QString name, qreal factor)
extern "C" Q_DECL_EXPORT
QHighDpiScaling::ScreenFactor *ritual_ZN15QHighDpiScaling12ScreenFactorC1E7QStringd(
    const QString *name,
    qreal factor) {
  return new QHighDpiScaling::ScreenFactor(*name, factor);
}

//  reads the data member QString QHighDpiScaling::ScreenFactor::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QHighDpiScaling12ScreenFactor4name(
    QHighDpiScaling::ScreenFactor *self) {
  return new QString(self->name);
}

//  writes the data member QString QHighDpiScaling::ScreenFactor::name
extern "C" Q_DECL_EXPORT
void ritual_set_15QHighDpiScaling12ScreenFactor4name(
    QHighDpiScaling::ScreenFactor *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member qreal QHighDpiScaling::ScreenFactor::factor
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QHighDpiScaling12ScreenFactor6factor(
    QHighDpiScaling::ScreenFactor *self) {
  return self->factor;
}

//  writes the data member qreal QHighDpiScaling::ScreenFactor::factor
extern "C" Q_DECL_EXPORT
void ritual_set_15QHighDpiScaling12ScreenFactor6factor(
    QHighDpiScaling::ScreenFactor *self,
    qreal value) {
  self->factor = value;
}

#endif  // !defined(QT_NO_HIGHDPISCALING)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_HIGHDPISCALING)

//  QList<QHighDpiScaling::ScreenFactor>::QList()
extern "C" Q_DECL_EXPORT
QList<QHighDpiScaling::ScreenFactor> *ritual_list_make_QHighDpiScaling__ScreenFactor() {
  return new QList<QHighDpiScaling::ScreenFactor>();
}

//  void QList<QHighDpiScaling::ScreenFactor>::append(const
//      QHighDpiScaling::ScreenFactor &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QHighDpiScaling__ScreenFactor(
    QList<QHighDpiScaling::ScreenFactor> *self,
    const QHighDpiScaling::ScreenFactor *element) {
  self->append(*element);
}

//  qsizetype QList<QHighDpiScaling::ScreenFactor>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QHighDpiScaling__ScreenFactor(
    const QList<QHighDpiScaling::ScreenFactor> *self) {
  return self->size();
}

//  const QHighDpiScaling::ScreenFactor
//      &QList<QHighDpiScaling::ScreenFactor>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QHighDpiScaling::ScreenFactor *ritual_list_at_QHighDpiScaling__ScreenFactor(
    const QList<QHighDpiScaling::ScreenFactor> *self,
    long long index) {
  return new QHighDpiScaling::ScreenFactor(self->at(index));
}

//  QList<QHighDpiScaling::ScreenFactor>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QHighDpiScaling__ScreenFactor(
    QList<QHighDpiScaling::ScreenFactor> *self) {
  delete self;
}

#endif  // !defined(QT_NO_HIGHDPISCALING)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_HIGHDPISCALING)

//  QHighDpiScaling::ScreenFactor::~ScreenFactor()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QHighDpiScaling12ScreenFactorD1Ev(
    QHighDpiScaling::ScreenFactor *self) {
  delete self;
}

#endif  // !defined(QT_NO_HIGHDPISCALING)
