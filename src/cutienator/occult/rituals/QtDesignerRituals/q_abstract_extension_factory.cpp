//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/extension.h, Qt 6.12.0. Changes made here are lost.
#include <QtDesigner/extension.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QAbstractExtensionFactory that Python can take functions over in. Every QAbstractExtensionFactory
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQAbstractExtensionFactoryCall0)(const void *, QObject *, const QString *, int *);
class CuteQAbstractExtensionFactory : public QAbstractExtensionFactory {
public:
  using QAbstractExtensionFactory::QAbstractExtensionFactory;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK25QAbstractExtensionFactory9extensionEP7QObjectRK7QString")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  QObject *QAbstractExtensionFactory::extension(QObject *object, const
  //      QString &iid) const
  QObject *extension(QObject *object, const QString &iid) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAbstractExtensionFactoryCall0 cuteCall = reinterpret_cast<CuteQAbstractExtensionFactoryCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, object, &iid, &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return nullptr;
  }
};

//  QAbstractExtensionFactory::~QAbstractExtensionFactory()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractExtensionFactoryD1Ev(
    QAbstractExtensionFactory *self) {
  delete self;
}

//  QObject *QAbstractExtensionFactory::extension(QObject *object, const
//      QString &iid) const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK25QAbstractExtensionFactory9extensionEP7QObjectRK7QString(
    const QAbstractExtensionFactory *self,
    QObject *object,
    const QString *iid) {
  return self->extension(object, *iid);
}

//  QAbstractExtensionFactory::QAbstractExtensionFactory()
extern "C" Q_DECL_EXPORT
QAbstractExtensionFactory *ritual_ZN25QAbstractExtensionFactoryC1Ev() {
  return new CuteQAbstractExtensionFactory();
}

//  a Python function taken by a CuteQAbstractExtensionFactory, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractExtensionFactory(
    QAbstractExtensionFactory *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractExtensionFactory *>(self)->take(key, call);
}

//  the QMetaType of QAbstractExtensionFactory, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractExtensionFactory() {
  return new QMetaType(QMetaType::fromType<QAbstractExtensionFactory>());
}

//  QList<QAbstractExtensionFactory *>::QList()
extern "C" Q_DECL_EXPORT
QList<QAbstractExtensionFactory *> *ritual_list_make_QAbstractExtensionFactory_ptr() {
  return new QList<QAbstractExtensionFactory *>();
}

//  void QList<QAbstractExtensionFactory *>::append(const
//      QAbstractExtensionFactory * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QAbstractExtensionFactory_ptr(
    QList<QAbstractExtensionFactory *> *self,
    QAbstractExtensionFactory *element) {
  self->append(element);
}

//  qsizetype QList<QAbstractExtensionFactory *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QAbstractExtensionFactory_ptr(
    const QList<QAbstractExtensionFactory *> *self) {
  return self->size();
}

//  const QAbstractExtensionFactory * &QList<QAbstractExtensionFactory
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QAbstractExtensionFactory *ritual_list_at_QAbstractExtensionFactory_ptr(
    const QList<QAbstractExtensionFactory *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QAbstractExtensionFactory *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QAbstractExtensionFactory_ptr(
    QList<QAbstractExtensionFactory *> *self) {
  delete self;
}

//  the QMetaType of QList<QAbstractExtensionFactory *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QAbstractExtensionFactory_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QAbstractExtensionFactory *>>());
}

//  the QMetaSequence of QList<QAbstractExtensionFactory *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QAbstractExtensionFactory_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QAbstractExtensionFactory *>>());
}
