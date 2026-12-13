//  Written by dev_tooling.RitualGenerator from the records of
//  QtHelp/qhelpenginecore.h, Qt 6.12.0. Changes made here are lost, save
//  cuteFutureResultAt, ritual_cute_future_base_help_index,
//  ritual_cute_future_result_at_help_index,
//  ritual_cute_future_results_help_index,
//  ritual_cute_future_base_help_content,
//  ritual_cute_future_result_at_help_content,
//  ritual_get_QHelpEngineCore__ssp_QHelpContentItem,
//  ritual_drop_QHelpEngineCore__ssp_QHelpContentItem, written by hand on
//  2026-12-07, and cuteFutureTakeResult,
//  ritual_cute_future_take_result_help_index,
//  ritual_cute_future_take_result_help_content, cuteFutureBegin,
//  cuteFutureStep, cuteFutureRead, ritual_cute_future_copy_help_index,
//  ritual_cute_future_begin_help_index, ritual_cute_future_end_help_index,
//  ritual_cute_future_iterator_step_help_index,
//  ritual_cute_future_iterator_equal_help_index,
//  ritual_cute_future_iterator_read_help_index,
//  ritual_cute_future_iterator_copy_help_index,
//  ritual_cute_future_iterator_drop_help_index,
//  ritual_cute_future_copy_help_content,
//  ritual_cute_future_begin_help_content,
//  ritual_cute_future_end_help_content,
//  ritual_cute_future_iterator_step_help_content,
//  ritual_cute_future_iterator_equal_help_content,
//  ritual_cute_future_iterator_read_help_content,
//  ritual_cute_future_iterator_copy_help_content,
//  ritual_cute_future_iterator_drop_help_content, written by hand on
//  2026-12-12, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qglobal.h>
#include <QtHelp/qhelpenginecore.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qbytearray.h>
#include <QtHelp/qhelplink.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/QList>
#include <QtCore/QStringList>
#include <QtCore/QString>
#include <QtCore/QFuture>
#include <memory>
#include <QtHelp/QHelpContentItem>

//  A QHelpEngineCore that Python can take functions over in. Every QHelpEngineCore
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQHelpEngineCoreCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQHelpEngineCoreCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHelpEngineCoreCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHelpEngineCoreCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHelpEngineCoreCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHelpEngineCoreCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHelpEngineCoreCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQHelpEngineCore : public QHelpEngineCore {
public:
  using QHelpEngineCore::QHelpEngineCore;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQHelpEngineCoreCall0 call = reinterpret_cast<CuteQHelpEngineCoreCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQHelpEngineCoreCall1 call = reinterpret_cast<CuteQHelpEngineCoreCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQHelpEngineCoreCall2 call = reinterpret_cast<CuteQHelpEngineCoreCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQHelpEngineCoreCall3 call = reinterpret_cast<CuteQHelpEngineCoreCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQHelpEngineCoreCall4 call = reinterpret_cast<CuteQHelpEngineCoreCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQHelpEngineCoreCall5 call = reinterpret_cast<CuteQHelpEngineCoreCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQHelpEngineCoreCall6 call = reinterpret_cast<CuteQHelpEngineCoreCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QHelpEngineCore::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QHelpEngineCore::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QHelpEngineCore::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QHelpEngineCore10metaObjectEv(
    const QHelpEngineCore *self) {
  return self->metaObject();
}

//  void *QHelpEngineCore::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QHelpEngineCore11qt_metacastEPKc(
    QHelpEngineCore *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QHelpEngineCore::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QHelpEngineCore11qt_metacallEN11QMetaObject4CallEiPPv(
    QHelpEngineCore *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QHelpEngineCore::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QHelpEngineCore2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QHelpEngineCore::tr(s, c, n));
}

//  QHelpEngineCore::QHelpEngineCore(const QString &collectionFile, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QHelpEngineCore *ritual_ZN15QHelpEngineCoreC1ERK7QStringP7QObject(
    const QString *collectionFile,
    QObject *parent) {
  return new CuteQHelpEngineCore(*collectionFile, parent);
}

//  QHelpEngineCore::~QHelpEngineCore()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QHelpEngineCoreD1Ev(QHelpEngineCore *self) {
  delete self;
}

//  bool QHelpEngineCore::isReadOnly() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QHelpEngineCore10isReadOnlyEv(const QHelpEngineCore *self) {
  return self->isReadOnly();
}

//  void QHelpEngineCore::setReadOnly(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QHelpEngineCore11setReadOnlyEb(
    QHelpEngineCore *self,
    bool enable) {
  self->setReadOnly(enable);
}

//  QHelpFilterEngine *QHelpEngineCore::filterEngine() const
extern "C" Q_DECL_EXPORT
QHelpFilterEngine *ritual_ZNK15QHelpEngineCore12filterEngineEv(
    const QHelpEngineCore *self) {
  return self->filterEngine();
}

//  bool QHelpEngineCore::setupData()
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QHelpEngineCore9setupDataEv(QHelpEngineCore *self) {
  return self->setupData();
}

//  QString QHelpEngineCore::collectionFile() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QHelpEngineCore14collectionFileEv(
    const QHelpEngineCore *self) {
  return new QString(self->collectionFile());
}

//  void QHelpEngineCore::setCollectionFile(const QString &fileName)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QHelpEngineCore17setCollectionFileERK7QString(
    QHelpEngineCore *self,
    const QString *fileName) {
  self->setCollectionFile(*fileName);
}

//  bool QHelpEngineCore::copyCollectionFile(const QString &fileName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QHelpEngineCore18copyCollectionFileERK7QString(
    QHelpEngineCore *self,
    const QString *fileName) {
  return self->copyCollectionFile(*fileName);
}

//  QString QHelpEngineCore::namespaceName(const QString
//      &documentationFileName)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QHelpEngineCore13namespaceNameERK7QString(
    const QString *documentationFileName) {
  return new QString(QHelpEngineCore::namespaceName(*documentationFileName));
}

//  bool QHelpEngineCore::registerDocumentation(const QString
//      &documentationFileName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QHelpEngineCore21registerDocumentationERK7QString(
    QHelpEngineCore *self,
    const QString *documentationFileName) {
  return self->registerDocumentation(*documentationFileName);
}

//  bool QHelpEngineCore::unregisterDocumentation(const QString
//      &namespaceName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QHelpEngineCore23unregisterDocumentationERK7QString(
    QHelpEngineCore *self,
    const QString *namespaceName) {
  return self->unregisterDocumentation(*namespaceName);
}

//  QString QHelpEngineCore::documentationFileName(const QString
//      &namespaceName)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QHelpEngineCore21documentationFileNameERK7QString(
    QHelpEngineCore *self,
    const QString *namespaceName) {
  return new QString(self->documentationFileName(*namespaceName));
}

//  QStringList QHelpEngineCore::registeredDocumentations() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK15QHelpEngineCore24registeredDocumentationsEv(
    const QHelpEngineCore *self) {
  return new QList<QString>(self->registeredDocumentations());
}

//  QByteArray QHelpEngineCore::fileData(const QUrl &url) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK15QHelpEngineCore8fileDataERK4QUrl(
    const QHelpEngineCore *self,
    const QUrl *url) {
  return new QByteArray(self->fileData(*url));
}

//  QStringList QHelpEngineCore::customFilters() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK15QHelpEngineCore13customFiltersEv(
    const QHelpEngineCore *self) {
  return new QList<QString>(self->customFilters());
}

//  bool QHelpEngineCore::removeCustomFilter(const QString &filterName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QHelpEngineCore18removeCustomFilterERK7QString(
    QHelpEngineCore *self,
    const QString *filterName) {
  return self->removeCustomFilter(*filterName);
}

//  bool QHelpEngineCore::addCustomFilter(const QString &filterName, const
//      QStringList &attributes)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QHelpEngineCore15addCustomFilterERK7QStringRK5QListIS0_E(
    QHelpEngineCore *self,
    const QString *filterName,
    const QList<QString> *attributes) {
  return self->addCustomFilter(*filterName, *attributes);
}

//  QStringList QHelpEngineCore::filterAttributes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK15QHelpEngineCore16filterAttributesEv(
    const QHelpEngineCore *self) {
  return new QList<QString>(self->filterAttributes());
}

//  QStringList QHelpEngineCore::filterAttributes(const QString &filterName)
//      const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK15QHelpEngineCore16filterAttributesERK7QString(
    const QHelpEngineCore *self,
    const QString *filterName) {
  return new QList<QString>(self->filterAttributes(*filterName));
}

//  QString QHelpEngineCore::currentFilter() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QHelpEngineCore13currentFilterEv(
    const QHelpEngineCore *self) {
  return new QString(self->currentFilter());
}

//  void QHelpEngineCore::setCurrentFilter(const QString &filterName)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QHelpEngineCore16setCurrentFilterERK7QString(
    QHelpEngineCore *self,
    const QString *filterName) {
  self->setCurrentFilter(*filterName);
}

//  QList<QStringList> QHelpEngineCore::filterAttributeSets(const QString
//      &namespaceName) const
extern "C" Q_DECL_EXPORT
QList<QStringList> *ritual_ZNK15QHelpEngineCore19filterAttributeSetsERK7QString(
    const QHelpEngineCore *self,
    const QString *namespaceName) {
  return new QList<QStringList>(self->filterAttributeSets(*namespaceName));
}

//  QList<QUrl> QHelpEngineCore::files(const QString namespaceName, const
//      QStringList &filterAttributes, const QString &extensionFilter)
extern "C" Q_DECL_EXPORT
QList<QUrl> *ritual_ZN15QHelpEngineCore5filesE7QStringRK5QListIS0_ERKS0_(
    QHelpEngineCore *self,
    const QString *namespaceName,
    const QList<QString> *filterAttributes,
    const QString *extensionFilter) {
  return new QList<QUrl>(
      self->files(
          *namespaceName,
          *filterAttributes,
          *extensionFilter));
}

//  QList<QUrl> QHelpEngineCore::files(const QString namespaceName, const
//      QString &filterName, const QString &extensionFilter)
extern "C" Q_DECL_EXPORT
QList<QUrl> *ritual_ZN15QHelpEngineCore5filesE7QStringRKS0_S2_(
    QHelpEngineCore *self,
    const QString *namespaceName,
    const QString *filterName,
    const QString *extensionFilter) {
  return new QList<QUrl>(
      self->files(
          *namespaceName,
          *filterName,
          *extensionFilter));
}

//  QUrl QHelpEngineCore::findFile(const QUrl &url) const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK15QHelpEngineCore8findFileERK4QUrl(
    const QHelpEngineCore *self,
    const QUrl *url) {
  return new QUrl(self->findFile(*url));
}

//  QList<QHelpLink> QHelpEngineCore::documentsForIdentifier(const QString
//      &id) const
extern "C" Q_DECL_EXPORT
QList<QHelpLink> *ritual_ZNK15QHelpEngineCore22documentsForIdentifierERK7QString(
    const QHelpEngineCore *self,
    const QString *id) {
  return new QList<QHelpLink>(self->documentsForIdentifier(*id));
}

//  QList<QHelpLink> QHelpEngineCore::documentsForIdentifier(const QString
//      &id, const QString &filterName) const
extern "C" Q_DECL_EXPORT
QList<QHelpLink> *ritual_ZNK15QHelpEngineCore22documentsForIdentifierERK7QStringS2_(
    const QHelpEngineCore *self,
    const QString *id,
    const QString *filterName) {
  return new QList<QHelpLink>(
      self->documentsForIdentifier(
          *id,
          *filterName));
}

//  QList<QHelpLink> QHelpEngineCore::documentsForKeyword(const QString
//      &keyword) const
extern "C" Q_DECL_EXPORT
QList<QHelpLink> *ritual_ZNK15QHelpEngineCore19documentsForKeywordERK7QString(
    const QHelpEngineCore *self,
    const QString *keyword) {
  return new QList<QHelpLink>(self->documentsForKeyword(*keyword));
}

//  QList<QHelpLink> QHelpEngineCore::documentsForKeyword(const QString
//      &keyword, const QString &filterName) const
extern "C" Q_DECL_EXPORT
QList<QHelpLink> *ritual_ZNK15QHelpEngineCore19documentsForKeywordERK7QStringS2_(
    const QHelpEngineCore *self,
    const QString *keyword,
    const QString *filterName) {
  return new QList<QHelpLink>(
      self->documentsForKeyword(
          *keyword,
          *filterName));
}

//  bool QHelpEngineCore::removeCustomValue(const QString &key)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QHelpEngineCore17removeCustomValueERK7QString(
    QHelpEngineCore *self,
    const QString *key) {
  return self->removeCustomValue(*key);
}

//  QVariant QHelpEngineCore::customValue(const QString &key, const QVariant
//      &defaultValue) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK15QHelpEngineCore11customValueERK7QStringRK8QVariant(
    const QHelpEngineCore *self,
    const QString *key,
    const QVariant *defaultValue) {
  return new QVariant(self->customValue(*key, *defaultValue));
}

//  bool QHelpEngineCore::setCustomValue(const QString &key, const QVariant
//      &value)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QHelpEngineCore14setCustomValueERK7QStringRK8QVariant(
    QHelpEngineCore *self,
    const QString *key,
    const QVariant *value) {
  return self->setCustomValue(*key, *value);
}

//  QVariant QHelpEngineCore::metaData(const QString &documentationFileName,
//      const QString &name)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN15QHelpEngineCore8metaDataERK7QStringS2_(
    const QString *documentationFileName,
    const QString *name) {
  return new QVariant(
      QHelpEngineCore::metaData(
          *documentationFileName,
          *name));
}

//  QString QHelpEngineCore::error() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QHelpEngineCore5errorEv(const QHelpEngineCore *self) {
  return new QString(self->error());
}

//  void QHelpEngineCore::setAutoSaveFilter(bool save)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QHelpEngineCore17setAutoSaveFilterEb(
    QHelpEngineCore *self,
    bool save) {
  self->setAutoSaveFilter(save);
}

//  bool QHelpEngineCore::autoSaveFilter() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QHelpEngineCore14autoSaveFilterEv(
    const QHelpEngineCore *self) {
  return self->autoSaveFilter();
}

//  void QHelpEngineCore::setUsesFilterEngine(bool uses)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QHelpEngineCore19setUsesFilterEngineEb(
    QHelpEngineCore *self,
    bool uses) {
  self->setUsesFilterEngine(uses);
}

//  bool QHelpEngineCore::usesFilterEngine() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QHelpEngineCore16usesFilterEngineEv(
    const QHelpEngineCore *self) {
  return self->usesFilterEngine();
}

#if QT_CONFIG(future)
//  QFuture<std::shared_ptr<QHelpContentItem>>
//      QHelpEngineCore::requestContentForCurrentFilter() const
extern "C" Q_DECL_EXPORT
QFuture<std::shared_ptr<QHelpContentItem>> *ritual_ZNK15QHelpEngineCore30requestContentForCurrentFilterEv(
    const QHelpEngineCore *self) {
  return new QFuture<std::shared_ptr<QHelpContentItem>>(
      self->requestContentForCurrentFilter());
}
#endif  // QT_CONFIG(future)

#if QT_CONFIG(future)
//  QFuture<std::shared_ptr<QHelpContentItem>>
//      QHelpEngineCore::requestContent(const QString &filter) const
extern "C" Q_DECL_EXPORT
QFuture<std::shared_ptr<QHelpContentItem>> *ritual_ZNK15QHelpEngineCore14requestContentERK7QString(
    const QHelpEngineCore *self,
    const QString *filter) {
  return new QFuture<std::shared_ptr<QHelpContentItem>>(
      self->requestContent(
          *filter));
}
#endif  // QT_CONFIG(future)

#if QT_CONFIG(future)
//  QFuture<QStringList> QHelpEngineCore::requestIndexForCurrentFilter()
//      const
extern "C" Q_DECL_EXPORT
QFuture<QStringList> *ritual_ZNK15QHelpEngineCore28requestIndexForCurrentFilterEv(
    const QHelpEngineCore *self) {
  return new QFuture<QStringList>(self->requestIndexForCurrentFilter());
}
#endif  // QT_CONFIG(future)

#if QT_CONFIG(future)
//  QFuture<QStringList> QHelpEngineCore::requestIndex(const QString &filter)
//      const
extern "C" Q_DECL_EXPORT
QFuture<QStringList> *ritual_ZNK15QHelpEngineCore12requestIndexERK7QString(
    const QHelpEngineCore *self,
    const QString *filter) {
  return new QFuture<QStringList>(self->requestIndex(*filter));
}
#endif  // QT_CONFIG(future)

//  void QHelpEngineCore::setupStarted()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QHelpEngineCore12setupStartedEv(QHelpEngineCore *self) {
  self->setupStarted();
}

//  void QHelpEngineCore::setupFinished()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QHelpEngineCore13setupFinishedEv(QHelpEngineCore *self) {
  self->setupFinished();
}

//  void QHelpEngineCore::warning(const QString &msg)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QHelpEngineCore7warningERK7QString(
    QHelpEngineCore *self,
    const QString *msg) {
  self->warning(*msg);
}

//  void QHelpEngineCore::currentFilterChanged(const QString &newFilter)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QHelpEngineCore20currentFilterChangedERK7QString(
    QHelpEngineCore *self,
    const QString *newFilter) {
  self->currentFilterChanged(*newFilter);
}

//  void QHelpEngineCore::readersAboutToBeInvalidated()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QHelpEngineCore27readersAboutToBeInvalidatedEv(
    QHelpEngineCore *self) {
  self->readersAboutToBeInvalidated();
}

#if QT_DEPRECATED_SINCE(6, 8)
//  QHelpEngineCore::QHelpEngineCore(QHelpEngineCorePrivate
//      *helpEngineCorePrivate, QObject *parent)
extern "C" Q_DECL_EXPORT
QHelpEngineCore *ritual_ZN15QHelpEngineCoreC1EP22QHelpEngineCorePrivateP7QObject(
    QHelpEngineCorePrivate *helpEngineCorePrivate,
    QObject *parent) {
  return new CuteQHelpEngineCore(helpEngineCorePrivate, parent);
}
#endif  // QT_DEPRECATED_SINCE(6, 8)

//  a Python function taken by a CuteQHelpEngineCore, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QHelpEngineCore(
    QHelpEngineCore *self,
    const char *key,
    void *call) {
  return static_cast<CuteQHelpEngineCore *>(self)->take(key, call);
}

//  the method list moc wrote for QHelpEngineCore, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QHelpEngineCore() {
  return &QHelpEngineCore::staticMetaObject;
}

//  a QList<QStringList> a ritual of QHelpEngineCore gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QHelpEngineCore__QList_QStringList(
    QList<QStringList> *self) {
  delete self;
}

//  a QFuture<std::shared_ptr<QHelpContentItem>> a ritual of QHelpEngineCore
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QHelpEngineCore__QFuture_std_shared_ptr_QHelpContentItem(
    QFuture<std::shared_ptr<QHelpContentItem>> *self) {
  delete self;
}

//  a QFuture<QStringList> a ritual of QHelpEngineCore gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QHelpEngineCore__QFuture_QStringList(
    QFuture<QStringList> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.



//  Added by hand on 2026-12-07: the rituals of the two QFuture types the
//  functions above give, for the cute QFuture (QtCore/_q_future.py), under
//  the tags 'help_index', of QFuture<QStringList>, and 'help_content', of
//  QFuture<std::shared_ptr<QHelpContentItem>> (RitualGenerator wrote the
//  rituals removing them, above); and the shared pointer of one result,
//  'QHelpEngineCore__ssp_QHelpContentItem', which 'CuteMixin._cuteShared'
//  reads and lets go of.

#if QT_CONFIG(future)
namespace {

//  Written by hand on 2026-12-07: a copy, made for Python, of the result
//  at 'index' of a future, after Qt waited for it, as Qt's
//  'QFuture<T>::resultAt' waits; or none where the work ended with no
//  result there, where Qt's would read past its results, or where Qt
//  threw again the exception the future holds, which may not leave a
//  ritual. 'resultAt' waits again and may throw too, where the work
//  reported an exception after the first wait (reviewed by hand on
//  2026-12-07): so the whole is inside the 'try'.
template <typename T>
T *cuteFutureResultAt(const QFuture<T> *future, int index) {
  try {
    QFutureInterfaceBase state = QFutureInterfaceBase::get(*future);
    state.waitForResult(index);
    if (!future->isResultReadyAt(index))
      return nullptr;
    return new T(future->resultAt(index));
  } catch (...) {
    return nullptr;
  }
}

//  Written by hand on 2026-12-12: the first result of a future, moved
//  out of it for Python by Qt's 'QFuture<T>::takeResult', after Qt waited
//  for the work to end, as Qt's waits; the future then holds no results
//  and is no longer valid. None where Qt's would assert: the future is
//  not valid, as its result was taken already, or it has no result at 0,
//  as where the work was canceled or holds an exception, which Qt's
//  'isResultReadyAt' tells as no result; nor where Qt threw again the
//  exception the future holds, which may not leave a ritual. Python tells
//  these apart by the state of the future.
template <typename T>
T *cuteFutureTakeResult(QFuture<T> *future) {
  try {
    QFutureInterfaceBase state = QFutureInterfaceBase::get(*future);
    state.waitForResult(-1);
    if (!future->isValid() || !future->isResultReadyAt(0))
      return nullptr;
    return new T(future->takeResult());
  } catch (...) {
    return nullptr;
  }
}

//  Written by hand on 2026-12-12: an iterator at the first result of a
//  future, as Qt's 'QFuture<T>::begin() const' gives it, after Qt waited
//  for that result or for the end of the work; at the end where there is
//  none. None where Qt threw again the exception the future holds, which
//  may not leave a ritual. The iterator holds the address of the QFuture,
//  which Python keeps for as long as the iterator lives.
template <typename T>
typename QFuture<T>::const_iterator *cuteFutureBegin(
    const QFuture<T> *future) {
  try {
    return new typename QFuture<T>::const_iterator(future->begin());
  } catch (...) {
    return nullptr;
  }
}

//  Written by hand on 2026-12-12: steps an iterator of a future on to the
//  next result by Qt's 'operator++()', which waits for it, or for the end
//  of the work. False, and the iterator where it stood, where Qt threw
//  again the exception the future holds, which may not leave a ritual.
template <typename Iterator>
bool cuteFutureStep(Iterator *iterator) {
  try {
    ++(*iterator);
    return true;
  } catch (...) {
    return false;
  }
}

//  Written by hand on 2026-12-12: a copy, made for Python, of the result
//  an iterator of 'future' stands at, as Qt's 'operator*()' reads it. None
//  where there is none to read, where Qt's would read past the results:
//  the iterator stands at the end, or the results were taken out of the
//  future ('takeResult'), which is then not valid.
template <typename T>
T *cuteFutureRead(const typename QFuture<T>::const_iterator *iterator,
                  const QFuture<T> *future) {
  if (!future->isValid() || *iterator == future->end())
    return nullptr;
  return new T(*(*iterator));
}

}  // namespace

//  Written by hand on 2026-12-07: the state of a QFuture<QStringList>, as
//  Qt's 'QFutureInterfaceBase::get' copies it, which shares it.
extern "C" Q_DECL_EXPORT
QFutureInterfaceBase *ritual_cute_future_base_help_index(
    const QFuture<QStringList> *self) {
  return new QFutureInterfaceBase(QFutureInterfaceBase::get(*self));
}

//  Written by hand on 2026-12-07, for 'QFuture.result' and
//  'QFuture.resultAt' of a QFuture<QStringList>: Qt's 'QStringList
//  QFuture<QStringList>::resultAt(int index) const'; see
//  'cuteFutureResultAt'.
extern "C" Q_DECL_EXPORT
QStringList *ritual_cute_future_result_at_help_index(
    const QFuture<QStringList> *self,
    int index) {
  return cuteFutureResultAt(self, index);
}

//  Written by hand on 2026-12-07, for 'QFuture.results' of a
//  QFuture<QStringList>: Qt's 'QList<QStringList>
//  QFuture<QStringList>::results() const', or none where Qt threw again
//  the exception the future holds, which may not leave a ritual.
extern "C" Q_DECL_EXPORT
QList<QStringList> *ritual_cute_future_results_help_index(
    const QFuture<QStringList> *self) {
  try {
    return new QList<QStringList>(self->results());
  } catch (...) {
    return nullptr;
  }
}

//  Written by hand on 2026-12-07: the state of a
//  QFuture<std::shared_ptr<QHelpContentItem>>, as Qt's
//  'QFutureInterfaceBase::get' copies it, which shares it.
extern "C" Q_DECL_EXPORT
QFutureInterfaceBase *ritual_cute_future_base_help_content(
    const QFuture<std::shared_ptr<QHelpContentItem>> *self) {
  return new QFutureInterfaceBase(QFutureInterfaceBase::get(*self));
}

//  Written by hand on 2026-12-07, for 'QFuture.result' and
//  'QFuture.resultAt' of a QFuture<std::shared_ptr<QHelpContentItem>>:
//  Qt's 'std::shared_ptr<QHelpContentItem>
//  QFuture<std::shared_ptr<QHelpContentItem>>::resultAt(int index)
//  const', a copy of the shared pointer, which Python holds; see
//  'cuteFutureResultAt'.
extern "C" Q_DECL_EXPORT
std::shared_ptr<QHelpContentItem> *ritual_cute_future_result_at_help_content(
    const QFuture<std::shared_ptr<QHelpContentItem>> *self,
    int index) {
  return cuteFutureResultAt(self, index);
}

//  Written by hand on 2026-12-07: a std::shared_ptr<QHelpContentItem>
//  Python holds (get), as SmartPointerExpert writes it.
extern "C" Q_DECL_EXPORT
QHelpContentItem *ritual_get_QHelpEngineCore__ssp_QHelpContentItem(
    std::shared_ptr<QHelpContentItem> *self) {
  return self->get();
}

//  Written by hand on 2026-12-07: a std::shared_ptr<QHelpContentItem>
//  Python holds (drop), as SmartPointerExpert writes it.
extern "C" Q_DECL_EXPORT
void ritual_drop_QHelpEngineCore__ssp_QHelpContentItem(
    std::shared_ptr<QHelpContentItem> *self) {
  delete self;
}

//  Written by hand on 2026-12-12, for 'QFuture.takeResult' of a
//  QFuture<QStringList>: Qt's 'QStringList
//  QFuture<QStringList>::takeResult()'; see 'cuteFutureTakeResult'.
extern "C" Q_DECL_EXPORT
QStringList *ritual_cute_future_take_result_help_index(
    QFuture<QStringList> *self) {
  return cuteFutureTakeResult(self);
}

//  Written by hand on 2026-12-12, for 'QFuture.takeResult' of a
//  QFuture<std::shared_ptr<QHelpContentItem>>: Qt's
//  'std::shared_ptr<QHelpContentItem>
//  QFuture<std::shared_ptr<QHelpContentItem>>::takeResult()', the shared
//  pointer moved out of the future, which Python holds; see
//  'cuteFutureTakeResult'.
extern "C" Q_DECL_EXPORT
std::shared_ptr<QHelpContentItem> *ritual_cute_future_take_result_help_content(
    QFuture<std::shared_ptr<QHelpContentItem>> *self) {
  return cuteFutureTakeResult(self);
}

//  Written by hand on 2026-12-12, for 'QFuture.__copy__' of a
//  QFuture<QStringList>: Qt's copy constructor, whose copy shares the state
//  of the work.
extern "C" Q_DECL_EXPORT
QFuture<QStringList> *ritual_cute_future_copy_help_index(
    const QFuture<QStringList> *self) {
  return new QFuture<QStringList>(*self);
}

//  Written by hand on 2026-12-12, for 'QFuture.begin' and
//  'QFuture.constBegin' of a QFuture<QStringList>: Qt's 'const_iterator
//  QFuture<QStringList>::begin() const'; see 'cuteFutureBegin'.
extern "C" Q_DECL_EXPORT
QFuture<QStringList>::const_iterator *ritual_cute_future_begin_help_index(
    const QFuture<QStringList> *self) {
  return cuteFutureBegin(self);
}

//  Written by hand on 2026-12-12, for 'QFuture.end' and 'QFuture.constEnd'
//  of a QFuture<QStringList>: Qt's 'const_iterator
//  QFuture<QStringList>::end() const', which waits for nothing and throws
//  nothing.
extern "C" Q_DECL_EXPORT
QFuture<QStringList>::const_iterator *ritual_cute_future_end_help_index(
    const QFuture<QStringList> *self) {
  return new QFuture<QStringList>::const_iterator(self->end());
}

//  Written by hand on 2026-12-12, for 'QFuture.const_iterator' of a
//  QFuture<QStringList>: Qt's 'const_iterator
//  &const_iterator::operator++()'; see 'cuteFutureStep'.
extern "C" Q_DECL_EXPORT
bool ritual_cute_future_iterator_step_help_index(
    QFuture<QStringList>::const_iterator *self) {
  return cuteFutureStep(self);
}

//  Written by hand on 2026-12-12, for 'QFuture.const_iterator' of a
//  QFuture<QStringList>: Qt's 'operator==' of two iterators, whether both
//  stand at the same place among the results.
extern "C" Q_DECL_EXPORT
bool ritual_cute_future_iterator_equal_help_index(
    const QFuture<QStringList>::const_iterator *self,
    const QFuture<QStringList>::const_iterator *other) {
  return *self == *other;
}

//  Written by hand on 2026-12-12, for 'QFuture.const_iterator' of a
//  QFuture<QStringList>: a copy, made for Python, of what Qt's 'const T
//  &const_iterator::operator*() const' reads; see 'cuteFutureRead'.
extern "C" Q_DECL_EXPORT
QStringList *ritual_cute_future_iterator_read_help_index(
    const QFuture<QStringList>::const_iterator *self,
    const QFuture<QStringList> *future) {
  return cuteFutureRead<QStringList>(self, future);
}

//  Written by hand on 2026-12-12, for 'QFuture.const_iterator' of a
//  QFuture<QStringList>: Qt's copy constructor of the iterator.
extern "C" Q_DECL_EXPORT
QFuture<QStringList>::const_iterator *ritual_cute_future_iterator_copy_help_index(
    const QFuture<QStringList>::const_iterator *self) {
  return new QFuture<QStringList>::const_iterator(*self);
}

//  Written by hand on 2026-12-12: removes an iterator of a
//  QFuture<QStringList> a ritual above made.
extern "C" Q_DECL_EXPORT
void ritual_cute_future_iterator_drop_help_index(
    QFuture<QStringList>::const_iterator *self) {
  delete self;
}

//  Written by hand on 2026-12-12, for 'QFuture.__copy__' of a
//  QFuture<std::shared_ptr<QHelpContentItem>>: Qt's copy constructor, whose
//  copy shares the state of the work.
extern "C" Q_DECL_EXPORT
QFuture<std::shared_ptr<QHelpContentItem>> *ritual_cute_future_copy_help_content(
    const QFuture<std::shared_ptr<QHelpContentItem>> *self) {
  return new QFuture<std::shared_ptr<QHelpContentItem>>(*self);
}

//  Written by hand on 2026-12-12, for 'QFuture.begin' and
//  'QFuture.constBegin' of a QFuture<std::shared_ptr<QHelpContentItem>>:
//  Qt's 'const_iterator QFuture<std::shared_ptr<QHelpContentItem>>::begin()
//  const'; see 'cuteFutureBegin'.
extern "C" Q_DECL_EXPORT
QFuture<std::shared_ptr<QHelpContentItem>>::const_iterator *ritual_cute_future_begin_help_content(
    const QFuture<std::shared_ptr<QHelpContentItem>> *self) {
  return cuteFutureBegin(self);
}

//  Written by hand on 2026-12-12, for 'QFuture.end' and 'QFuture.constEnd'
//  of a QFuture<std::shared_ptr<QHelpContentItem>>: Qt's 'const_iterator
//  QFuture<std::shared_ptr<QHelpContentItem>>::end() const', which waits for
//  nothing and throws nothing.
extern "C" Q_DECL_EXPORT
QFuture<std::shared_ptr<QHelpContentItem>>::const_iterator *ritual_cute_future_end_help_content(
    const QFuture<std::shared_ptr<QHelpContentItem>> *self) {
  return new QFuture<std::shared_ptr<QHelpContentItem>>::const_iterator(self->end());
}

//  Written by hand on 2026-12-12, for 'QFuture.const_iterator' of a
//  QFuture<std::shared_ptr<QHelpContentItem>>: Qt's 'const_iterator
//  &const_iterator::operator++()'; see 'cuteFutureStep'.
extern "C" Q_DECL_EXPORT
bool ritual_cute_future_iterator_step_help_content(
    QFuture<std::shared_ptr<QHelpContentItem>>::const_iterator *self) {
  return cuteFutureStep(self);
}

//  Written by hand on 2026-12-12, for 'QFuture.const_iterator' of a
//  QFuture<std::shared_ptr<QHelpContentItem>>: Qt's 'operator==' of two
//  iterators, whether both stand at the same place among the results.
extern "C" Q_DECL_EXPORT
bool ritual_cute_future_iterator_equal_help_content(
    const QFuture<std::shared_ptr<QHelpContentItem>>::const_iterator *self,
    const QFuture<std::shared_ptr<QHelpContentItem>>::const_iterator *other) {
  return *self == *other;
}

//  Written by hand on 2026-12-12, for 'QFuture.const_iterator' of a
//  QFuture<std::shared_ptr<QHelpContentItem>>: a copy, made for Python, of
//  what Qt's 'const T &const_iterator::operator*() const' reads; see
//  'cuteFutureRead'.
extern "C" Q_DECL_EXPORT
std::shared_ptr<QHelpContentItem> *ritual_cute_future_iterator_read_help_content(
    const QFuture<std::shared_ptr<QHelpContentItem>>::const_iterator *self,
    const QFuture<std::shared_ptr<QHelpContentItem>> *future) {
  return cuteFutureRead<std::shared_ptr<QHelpContentItem>>(self, future);
}

//  Written by hand on 2026-12-12, for 'QFuture.const_iterator' of a
//  QFuture<std::shared_ptr<QHelpContentItem>>: Qt's copy constructor of the
//  iterator.
extern "C" Q_DECL_EXPORT
QFuture<std::shared_ptr<QHelpContentItem>>::const_iterator *ritual_cute_future_iterator_copy_help_content(
    const QFuture<std::shared_ptr<QHelpContentItem>>::const_iterator *self) {
  return new QFuture<std::shared_ptr<QHelpContentItem>>::const_iterator(*self);
}

//  Written by hand on 2026-12-12: removes an iterator of a
//  QFuture<std::shared_ptr<QHelpContentItem>> a ritual above made.
extern "C" Q_DECL_EXPORT
void ritual_cute_future_iterator_drop_help_content(
    QFuture<std::shared_ptr<QHelpContentItem>>::const_iterator *self) {
  delete self;
}
#endif  // QT_CONFIG(future)
