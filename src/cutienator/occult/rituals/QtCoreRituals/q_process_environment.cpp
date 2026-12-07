//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qprocess.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if (QT_CONFIG(processenvironment)) || (!QT_CONFIG(process))
#if QT_CONFIG(processenvironment)
#include <QtCore/qprocess.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QProcessEnvironment::QProcessEnvironment()
extern "C" Q_DECL_EXPORT
QProcessEnvironment *ritual_ZN19QProcessEnvironmentC1Ev() {
  return new QProcessEnvironment();
}

//  QProcessEnvironment::QProcessEnvironment(Initialization a0)
extern "C" Q_DECL_EXPORT
QProcessEnvironment *ritual_ZN19QProcessEnvironmentC1ENS_14InitializationE(
    QProcessEnvironment::Initialization a0) {
  return new QProcessEnvironment(a0);
}

//  QProcessEnvironment::QProcessEnvironment(const QProcessEnvironment
//      &other)
extern "C" Q_DECL_EXPORT
QProcessEnvironment *ritual_ZN19QProcessEnvironmentC1ERKS_(
    const QProcessEnvironment *other) {
  return new QProcessEnvironment(*other);
}

//  QProcessEnvironment::~QProcessEnvironment()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QProcessEnvironmentD1Ev(QProcessEnvironment *self) {
  delete self;
}

//  QProcessEnvironment &QProcessEnvironment::operator=(QProcessEnvironment
//      &&other)
extern "C" Q_DECL_EXPORT
QProcessEnvironment *ritual_ZN19QProcessEnvironmentaSEOS_(
    QProcessEnvironment *self,
    QProcessEnvironment *other) {
  return &(self->operator=(std::move(*other)));
}

//  QProcessEnvironment &QProcessEnvironment::operator=(const
//      QProcessEnvironment &other)
extern "C" Q_DECL_EXPORT
QProcessEnvironment *ritual_ZN19QProcessEnvironmentaSERKS_(
    QProcessEnvironment *self,
    const QProcessEnvironment *other) {
  return &(self->operator=(*other));
}

//  void QProcessEnvironment::swap(QProcessEnvironment &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QProcessEnvironment4swapERS_(
    QProcessEnvironment *self,
    QProcessEnvironment *other) {
  self->swap(*other);
}

//  bool QProcessEnvironment::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QProcessEnvironment7isEmptyEv(
    const QProcessEnvironment *self) {
  return self->isEmpty();
}

//  bool QProcessEnvironment::inheritsFromParent() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QProcessEnvironment18inheritsFromParentEv(
    const QProcessEnvironment *self) {
  return self->inheritsFromParent();
}

//  void QProcessEnvironment::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QProcessEnvironment5clearEv(QProcessEnvironment *self) {
  self->clear();
}

//  bool QProcessEnvironment::contains(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QProcessEnvironment8containsERK7QString(
    const QProcessEnvironment *self,
    const QString *name) {
  return self->contains(*name);
}

//  void QProcessEnvironment::insert(const QString &name, const QString
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QProcessEnvironment6insertERK7QStringS2_(
    QProcessEnvironment *self,
    const QString *name,
    const QString *value) {
  self->insert(*name, *value);
}

//  void QProcessEnvironment::remove(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QProcessEnvironment6removeERK7QString(
    QProcessEnvironment *self,
    const QString *name) {
  self->remove(*name);
}

//  QString QProcessEnvironment::value(const QString &name, const QString
//      &defaultValue) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QProcessEnvironment5valueERK7QStringS2_(
    const QProcessEnvironment *self,
    const QString *name,
    const QString *defaultValue) {
  return new QString(self->value(*name, *defaultValue));
}

//  QStringList QProcessEnvironment::toStringList() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK19QProcessEnvironment12toStringListEv(
    const QProcessEnvironment *self) {
  return new QList<QString>(self->toStringList());
}

//  QStringList QProcessEnvironment::keys() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK19QProcessEnvironment4keysEv(
    const QProcessEnvironment *self) {
  return new QList<QString>(self->keys());
}

//  void QProcessEnvironment::insert(const QProcessEnvironment &e)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QProcessEnvironment6insertERKS_(
    QProcessEnvironment *self,
    const QProcessEnvironment *e) {
  self->insert(*e);
}

//  QProcessEnvironment QProcessEnvironment::systemEnvironment()
extern "C" Q_DECL_EXPORT
QProcessEnvironment *ritual_ZN19QProcessEnvironment17systemEnvironmentEv() {
  return new QProcessEnvironment(QProcessEnvironment::systemEnvironment());
}

//  bool operator==(const QProcessEnvironment &lhs, const QProcessEnvironment
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK19QProcessEnvironmentS1_(
    const QProcessEnvironment *lhs,
    const QProcessEnvironment *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QProcessEnvironment &lhs, const QProcessEnvironment
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK19QProcessEnvironmentS1_(
    const QProcessEnvironment *lhs,
    const QProcessEnvironment *rhs) {
  return operator!=(*lhs, *rhs);
}

#endif  // QT_CONFIG(processenvironment)
#endif  // (QT_CONFIG(processenvironment)) || (!QT_CONFIG(process))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(processenvironment)) || (!QT_CONFIG(process))
#if QT_CONFIG(processenvironment)

//  the QMetaType of QProcessEnvironment, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QProcessEnvironment() {
  return new QMetaType(QMetaType::fromType<QProcessEnvironment>());
}

#endif  // QT_CONFIG(processenvironment)
#endif  // (QT_CONFIG(processenvironment)) || (!QT_CONFIG(process))
