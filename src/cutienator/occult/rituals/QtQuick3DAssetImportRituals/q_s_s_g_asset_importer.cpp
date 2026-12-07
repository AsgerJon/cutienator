//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DAsset
//  Import/6.12.0/QtQuick3DAssetImport/private/qssgassetimporter_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DAssetImport/private/qtquick3dassetimportglobal_p.h>
#include <QtQuick3DAssetImport/QtQuick3DAssetImport>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DAssetImport/private/qssgassetimporter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qjsonobject.h>
#include <QtCore/qdir.h>
#include <QtCore/qurl.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QSSGAssetImporter that Python can take functions over in. Every QSSGAssetImporter
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef QString * (*CuteQSSGAssetImporterCall0)(const void *, int *);
typedef const QList<QString> * (*CuteQSSGAssetImporterCall1)(const void *, int *);
typedef QString * (*CuteQSSGAssetImporterCall2)(const void *, int *);
typedef QString * (*CuteQSSGAssetImporterCall3)(const void *, int *);
typedef const QJsonObject * (*CuteQSSGAssetImporterCall4)(const void *, int *);
typedef QString * (*CuteQSSGAssetImporterCall5)(const void *, int *);
typedef QString * (*CuteQSSGAssetImporterCall6)(const void *, const QString *, const QDir *, const QJsonObject *, QStringList *, int *);
typedef QString * (*CuteQSSGAssetImporterCall7)(const void *, const QUrl *, const QJsonObject *, QSSGSceneDesc::Scene *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSSGAssetImporterCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSSGAssetImporterCall9)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSSGAssetImporterCall10)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSSGAssetImporterCall11)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSSGAssetImporterCall12)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSSGAssetImporterCall13)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSSGAssetImporterCall14)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSSGAssetImporter : public QSSGAssetImporter {
public:
  using QSSGAssetImporter::QSSGAssetImporter;
  void *taken[15] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK17QSSGAssetImporter4nameEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QSSGAssetImporter15inputExtensionsEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QSSGAssetImporter15outputExtensionEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QSSGAssetImporter4typeEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QSSGAssetImporter13importOptionsEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QSSGAssetImporter15typeDescriptionEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QSSGAssetImporter6importERK7QStringRK4QDirRK11QJsonObjectP5QListIS0_E")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QSSGAssetImporter6importERK4QUrlRK11QJsonObjectRN13QSSGSceneDesc5SceneE")) {
      taken[7] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QString QSSGAssetImporter::name() const
  QString name() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSSGAssetImporterCall0 cuteCall = reinterpret_cast<CuteQSSGAssetImporterCall0>(taken[0]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  QStringList QSSGAssetImporter::inputExtensions() const
  QStringList inputExtensions() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSSGAssetImporterCall1 cuteCall = reinterpret_cast<CuteQSSGAssetImporterCall1>(taken[1]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QStringList();
  }

  //  QString QSSGAssetImporter::outputExtension() const
  QString outputExtension() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSSGAssetImporterCall2 cuteCall = reinterpret_cast<CuteQSSGAssetImporterCall2>(taken[2]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  QString QSSGAssetImporter::type() const
  QString type() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSSGAssetImporterCall3 cuteCall = reinterpret_cast<CuteQSSGAssetImporterCall3>(taken[3]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  QJsonObject QSSGAssetImporter::importOptions() const
  QJsonObject importOptions() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSSGAssetImporterCall4 cuteCall = reinterpret_cast<CuteQSSGAssetImporterCall4>(taken[4]);
      const QJsonObject * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QJsonObject();
  }

  //  QString QSSGAssetImporter::typeDescription() const
  QString typeDescription() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSSGAssetImporterCall5 cuteCall = reinterpret_cast<CuteQSSGAssetImporterCall5>(taken[5]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  QString QSSGAssetImporter::import(const QString &sourceFile, const
  //      QDir &savePath, const QJsonObject &options, QStringList
  //      *generatedFiles)
  QString import(
      const QString &sourceFile,
      const QDir &savePath,
      const QJsonObject &options,
      QStringList *generatedFiles) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSSGAssetImporterCall6 cuteCall = reinterpret_cast<CuteQSSGAssetImporterCall6>(taken[6]);
      QString * cuteGiven = cuteCall(this, &sourceFile, &savePath, &options, generatedFiles, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  QString QSSGAssetImporter::import(const QUrl &url, const QJsonObject
  //      &options, QSSGSceneDesc::Scene &scene)
  QString import(
      const QUrl &url,
      const QJsonObject &options,
      QSSGSceneDesc::Scene &scene) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQSSGAssetImporterCall7 cuteCall = reinterpret_cast<CuteQSSGAssetImporterCall7>(taken[7]);
      QString * cuteGiven = cuteCall(this, &url, &options, &scene, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQSSGAssetImporterCall8 cuteCall = reinterpret_cast<CuteQSSGAssetImporterCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQSSGAssetImporterCall9 cuteCall = reinterpret_cast<CuteQSSGAssetImporterCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQSSGAssetImporterCall10 cuteCall = reinterpret_cast<CuteQSSGAssetImporterCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQSSGAssetImporterCall11 cuteCall = reinterpret_cast<CuteQSSGAssetImporterCall11>(taken[11]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQSSGAssetImporterCall12 cuteCall = reinterpret_cast<CuteQSSGAssetImporterCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQSSGAssetImporterCall13 cuteCall = reinterpret_cast<CuteQSSGAssetImporterCall13>(taken[13]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQSSGAssetImporterCall14 cuteCall = reinterpret_cast<CuteQSSGAssetImporterCall14>(taken[14]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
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
    return cuteClassMeta ? cuteClassMeta : QSSGAssetImporter::metaObject();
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
    return QSSGAssetImporter::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSSGAssetImporter::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QSSGAssetImporter10metaObjectEv(
    const QSSGAssetImporter *self) {
  return self->metaObject();
}

//  void *QSSGAssetImporter::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QSSGAssetImporter11qt_metacastEPKc(
    QSSGAssetImporter *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSSGAssetImporter::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QSSGAssetImporter11qt_metacallEN11QMetaObject4CallEiPPv(
    QSSGAssetImporter *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSSGAssetImporter::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QSSGAssetImporter2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QSSGAssetImporter::tr(s, c, n));
}

//  QString QSSGAssetImporter::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QSSGAssetImporter4nameEv(
    const QSSGAssetImporter *self) {
  return new QString(self->name());
}

//  QStringList QSSGAssetImporter::inputExtensions() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK17QSSGAssetImporter15inputExtensionsEv(
    const QSSGAssetImporter *self) {
  return new QList<QString>(self->inputExtensions());
}

//  QString QSSGAssetImporter::outputExtension() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QSSGAssetImporter15outputExtensionEv(
    const QSSGAssetImporter *self) {
  return new QString(self->outputExtension());
}

//  QString QSSGAssetImporter::type() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QSSGAssetImporter4typeEv(
    const QSSGAssetImporter *self) {
  return new QString(self->type());
}

//  QJsonObject QSSGAssetImporter::importOptions() const
extern "C" Q_DECL_EXPORT
QJsonObject *ritual_ZNK17QSSGAssetImporter13importOptionsEv(
    const QSSGAssetImporter *self) {
  return new QJsonObject(self->importOptions());
}

//  QString QSSGAssetImporter::typeDescription() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QSSGAssetImporter15typeDescriptionEv(
    const QSSGAssetImporter *self) {
  return new QString(self->typeDescription());
}

//  QString QSSGAssetImporter::import(const QString &sourceFile, const QDir
//      &savePath, const QJsonObject &options, QStringList *generatedFiles)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QSSGAssetImporter6importERK7QStringRK4QDirRK11QJsonObjectP5QListIS0_E(
    QSSGAssetImporter *self,
    const QString *sourceFile,
    const QDir *savePath,
    const QJsonObject *options,
    QStringList *generatedFiles) {
  return new QString(
      self->import(
          *sourceFile,
          *savePath,
          *options,
          generatedFiles));
}

//  QString QSSGAssetImporter::import(const QUrl &url, const QJsonObject
//      &options, QSSGSceneDesc::Scene &scene)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QSSGAssetImporter6importERK4QUrlRK11QJsonObjectRN13QSSGSceneDesc5SceneE(
    QSSGAssetImporter *self,
    const QUrl *url,
    const QJsonObject *options,
    QSSGSceneDesc::Scene *scene) {
  return new QString(self->import(*url, *options, *scene));
}

//  a Python function taken by a CuteQSSGAssetImporter, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSSGAssetImporter(
    QSSGAssetImporter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSSGAssetImporter *>(self)->take(key, call);
}

//  the method list moc wrote for QSSGAssetImporter, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSSGAssetImporter() {
  return &QSSGAssetImporter::staticMetaObject;
}

//  Added by hand on 2026-11-30: the rituals of QMap<QString,
//  QSSGAssetImporter *>, which the cute class calls; written as the
//  generator writes those of other maps.
#include <QtCore/qmap.h>
#include <iterator>

//  QMap<QString, QSSGAssetImporter *>: QMap<QString, QSSGAssetImporter *>()
extern "C" Q_DECL_EXPORT
QMap<QString, QSSGAssetImporter *> *ritual_map_make_QMap_QString_QSSGAssetImporter_ptr() {
  return new QMap<QString, QSSGAssetImporter *>();
}

//  QMap<QString, QSSGAssetImporter *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_QString_QSSGAssetImporter_ptr(
    QMap<QString, QSSGAssetImporter *> *self,
    const QString *key,
    QSSGAssetImporter *value) {
  self->insert(*key, value);
}

//  QMap<QString, QSSGAssetImporter *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_QString_QSSGAssetImporter_ptr(
    const QMap<QString, QSSGAssetImporter *> *self) {
  return self->size();
}

//  QMap<QString, QSSGAssetImporter *>: the key at a place
extern "C" Q_DECL_EXPORT
QString * ritual_map_key_QMap_QString_QSSGAssetImporter_ptr(
    const QMap<QString, QSSGAssetImporter *> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QMap<QString, QSSGAssetImporter *>: the value at a place
extern "C" Q_DECL_EXPORT
QSSGAssetImporter *ritual_map_value_QMap_QString_QSSGAssetImporter_ptr(
    const QMap<QString, QSSGAssetImporter *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QMap<QString, QSSGAssetImporter *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_QString_QSSGAssetImporter_ptr(
    const QMap<QString, QSSGAssetImporter *> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QMap<QString, QSSGAssetImporter *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QSSGAssetImporter *ritual_map_get_QMap_QString_QSSGAssetImporter_ptr(
    const QMap<QString, QSSGAssetImporter *> *self,
    const QString *key) {
  return self->value(*key);
}

//  QMap<QString, QSSGAssetImporter *>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_QString_QSSGAssetImporter_ptr(QMap<QString, QSSGAssetImporter *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QSSGAssetImporter *>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGAssetImporter *> *ritual_list_make_QSSGAssetImporter_ptr() {
  return new QList<QSSGAssetImporter *>();
}

//  void QList<QSSGAssetImporter *>::append(const QSSGAssetImporter * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGAssetImporter_ptr(
    QList<QSSGAssetImporter *> *self,
    QSSGAssetImporter *element) {
  self->append(element);
}

//  qsizetype QList<QSSGAssetImporter *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGAssetImporter_ptr(
    const QList<QSSGAssetImporter *> *self) {
  return self->size();
}

//  const QSSGAssetImporter * &QList<QSSGAssetImporter *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QSSGAssetImporter *ritual_list_at_QSSGAssetImporter_ptr(
    const QList<QSSGAssetImporter *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QSSGAssetImporter *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGAssetImporter_ptr(
    QList<QSSGAssetImporter *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QSSGAssetImporter *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGAssetImporter_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QSSGAssetImporter *>>());
}

//  the QMetaSequence of QList<QSSGAssetImporter *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGAssetImporter_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGAssetImporter *>>());
}

//  the QMetaType of QMap<QString, QSSGAssetImporter *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_QString_QSSGAssetImporter_ptr() {
  return new QMetaType(QMetaType::fromType<QMap<QString, QSSGAssetImporter *>>());
}

//  the QMetaAssociation of QMap<QString, QSSGAssetImporter *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_QString_QSSGAssetImporter_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<QString, QSSGAssetImporter *>>());
}
