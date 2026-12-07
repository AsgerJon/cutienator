//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlincubator.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlincubator.h>
#include <QtQml/qqmlerror.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  Only a class built on QQmlIncubator may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQmlIncubator : QQmlIncubator {
  using QQmlIncubator::statusChanged;
  using QQmlIncubator::setInitialState;
};

//  A QQmlIncubator that Python can take functions over in. Every QQmlIncubator
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlIncubatorCall0)(const void *, int, int *);
typedef void (*CuteQQmlIncubatorCall1)(const void *, QObject *, int *);
class CuteQQmlIncubator : public QQmlIncubator {
public:
  using QQmlIncubator::QQmlIncubator;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN13QQmlIncubator13statusChangedENS_6StatusE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QQmlIncubator15setInitialStateEP7QObject")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  void QQmlIncubator::statusChanged(Status a0)
  void statusChanged(QQmlIncubator::Status a0) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlIncubatorCall0 call = reinterpret_cast<CuteQQmlIncubatorCall0>(taken[0]);
      call(this, static_cast<int>(a0), &handled);
      if (handled) return;
    }
    QQmlIncubator::statusChanged(a0);
  }

  //  void QQmlIncubator::setInitialState(QObject *a0)
  void setInitialState(QObject *a0) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlIncubatorCall1 call = reinterpret_cast<CuteQQmlIncubatorCall1>(taken[1]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQmlIncubator::setInitialState(a0);
  }
};

//  QQmlIncubator::QQmlIncubator(IncubationMode a0)
extern "C" Q_DECL_EXPORT
QQmlIncubator *ritual_ZN13QQmlIncubatorC1ENS_14IncubationModeE(
    QQmlIncubator::IncubationMode a0) {
  return new CuteQQmlIncubator(a0);
}

//  QQmlIncubator::~QQmlIncubator()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlIncubatorD1Ev(QQmlIncubator *self) {
  delete self;
}

//  void QQmlIncubator::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlIncubator5clearEv(QQmlIncubator *self) {
  self->clear();
}

//  void QQmlIncubator::forceCompletion()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlIncubator15forceCompletionEv(QQmlIncubator *self) {
  self->forceCompletion();
}

//  bool QQmlIncubator::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QQmlIncubator6isNullEv(const QQmlIncubator *self) {
  return self->isNull();
}

//  bool QQmlIncubator::isReady() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QQmlIncubator7isReadyEv(const QQmlIncubator *self) {
  return self->isReady();
}

//  bool QQmlIncubator::isError() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QQmlIncubator7isErrorEv(const QQmlIncubator *self) {
  return self->isError();
}

//  bool QQmlIncubator::isLoading() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QQmlIncubator9isLoadingEv(const QQmlIncubator *self) {
  return self->isLoading();
}

//  QList<QQmlError> QQmlIncubator::errors() const
extern "C" Q_DECL_EXPORT
QList<QQmlError> *ritual_ZNK13QQmlIncubator6errorsEv(
    const QQmlIncubator *self) {
  return new QList<QQmlError>(self->errors());
}

//  IncubationMode QQmlIncubator::incubationMode() const
extern "C" Q_DECL_EXPORT
QQmlIncubator::IncubationMode ritual_ZNK13QQmlIncubator14incubationModeEv(
    const QQmlIncubator *self) {
  return self->incubationMode();
}

//  Status QQmlIncubator::status() const
extern "C" Q_DECL_EXPORT
QQmlIncubator::Status ritual_ZNK13QQmlIncubator6statusEv(
    const QQmlIncubator *self) {
  return self->status();
}

//  QObject *QQmlIncubator::object() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK13QQmlIncubator6objectEv(const QQmlIncubator *self) {
  return self->object();
}

//  void QQmlIncubator::setInitialProperties(const QVariantMap
//      &initialProperties)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlIncubator20setInitialPropertiesERK4QMapI7QString8QVariantE(
    QQmlIncubator *self,
    const QMap<QString, QVariant> *initialProperties) {
  self->setInitialProperties(*initialProperties);
}

//  void QQmlIncubator::statusChanged(Status a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlIncubator13statusChangedENS_6StatusE(
    QQmlIncubator *self,
    QQmlIncubator::Status a0) {
  self->statusChanged(a0);
}

//  void QQmlIncubator::setInitialState(QObject *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlIncubator15setInitialStateEP7QObject(
    QQmlIncubator *self,
    QObject *a0) {
  self->setInitialState(a0);
}

//  a Python function taken by a CuteQQmlIncubator, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlIncubator(
    QQmlIncubator *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlIncubator *>(self)->take(key, call);
}

//  void QQmlIncubator::statusChanged(Status a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QQmlIncubator13statusChangedENS_6StatusE(
    QQmlIncubator *self,
    QQmlIncubator::Status a0) {
  static_cast<OwnQQmlIncubator *>(self)->OwnQQmlIncubator::statusChanged(a0);
}

//  void QQmlIncubator::setInitialState(QObject *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QQmlIncubator15setInitialStateEP7QObject(
    QQmlIncubator *self,
    QObject *a0) {
  static_cast<OwnQQmlIncubator *>(self)->OwnQQmlIncubator::setInitialState(
      a0);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQmlIncubatorPrivate * QQmlIncubator::d
extern "C" Q_DECL_EXPORT
QQmlIncubatorPrivate *ritual_get_13QQmlIncubator1d(QQmlIncubator *self) {
  return self->d;
}

//  writes the data member QQmlIncubatorPrivate * QQmlIncubator::d
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlIncubator1d(
    QQmlIncubator *self,
    QQmlIncubatorPrivate *value) {
  self->d = value;
}

//  QList<QQmlIncubator *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlIncubator *> *ritual_list_make_QQmlIncubator_ptr() {
  return new QList<QQmlIncubator *>();
}

//  void QList<QQmlIncubator *>::append(const QQmlIncubator * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlIncubator_ptr(
    QList<QQmlIncubator *> *self,
    QQmlIncubator *element) {
  self->append(element);
}

//  qsizetype QList<QQmlIncubator *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlIncubator_ptr(
    const QList<QQmlIncubator *> *self) {
  return self->size();
}

//  const QQmlIncubator * &QList<QQmlIncubator *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQmlIncubator *ritual_list_at_QQmlIncubator_ptr(
    const QList<QQmlIncubator *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQmlIncubator *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlIncubator_ptr(QList<QQmlIncubator *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlIncubator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlIncubator() {
  return new QMetaType(QMetaType::fromType<QQmlIncubator>());
}

//  the QMetaType of QList<QQmlIncubator *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlIncubator_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QQmlIncubator *>>());
}

//  the QMetaSequence of QList<QQmlIncubator *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlIncubator_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlIncubator *>>());
}
