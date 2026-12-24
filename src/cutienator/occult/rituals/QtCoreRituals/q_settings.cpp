//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qsettings.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQSettings', 'CutePlacedQSettings',
//  'ritual_cute_placed_size_QSettings', 'ritual_cute_place_QSettings',
//  written by hand on 2026-12-24, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtCore/qglobal.h>
#if QT_CONFIG(settings)
#if QT_CONFIG(settings)
#if !defined(QT_NO_QOBJECT)
#include <QtCore/qsettings.h>
#include <QtCore/qstring.h>
#include <QtCore/qanystringview.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QSettings may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQSettings : QSettings {
  using QSettings::event;
};

//  A QSettings that Python can take functions over in. Every QSettings
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(settings)
typedef bool (*CuteQSettingsCall0)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(settings)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSettingsCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSettingsCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSettingsCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSettingsCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSettingsCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSettingsCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSettings : public QSettings {
public:
  using QSettings::QSettings;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(settings)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(settings)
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
#if QT_CONFIG(settings)
  //  bool QSettings::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSettingsCall0 cuteCall = reinterpret_cast<CuteQSettingsCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSettings::event(event);
  }
#endif  // QT_CONFIG(settings)
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSettingsCall1 cuteCall = reinterpret_cast<CuteQSettingsCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSettingsCall2 cuteCall = reinterpret_cast<CuteQSettingsCall2>(taken[2]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSettingsCall3 cuteCall = reinterpret_cast<CuteQSettingsCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSettingsCall4 cuteCall = reinterpret_cast<CuteQSettingsCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSettingsCall5 cuteCall = reinterpret_cast<CuteQSettingsCall5>(taken[5]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSettingsCall6 cuteCall = reinterpret_cast<CuteQSettingsCall6>(taken[6]);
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

  //  By hand on 2026-12-24 (the ledger's P288): the function reading and
  //  writing the properties of the list (cuteMetaProperty of
  //  cute_slot_object), handed over by ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

  //  The list QML makes for one object that adds something to it, as a
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return QSettings::metaObject();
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
    //  By hand on 2026-12-24: the function of the properties, and each
    //  read and write of one handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757466) {
      cuteMetaProperty = reinterpret_cast<bool (*)(
          QObject *, const QMetaObject *, QMetaObject::Call, int,
          void **)>(cuteArguments[0]);
      return 1;
    }
    if (cuteClassMeta && cuteMetaProperty
        && cuteMetaProperty(this, cuteClassMeta, cuteKind, cuteIndex,
                            cuteArguments))
      return -1;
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
    return QSettings::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSettings::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK9QSettings10metaObjectEv(
    const QSettings *self) {
  return self->metaObject();
}

//  void *QSettings::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN9QSettings11qt_metacastEPKc(QSettings *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSettings::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN9QSettings11qt_metacallEN11QMetaObject4CallEiPPv(
    QSettings *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSettings::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN9QSettings2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QSettings::tr(s, c, n));
}

//  QSettings::QSettings(const QString &organization, const QString
//      &application, QObject *parent)
extern "C" Q_DECL_EXPORT
QSettings *ritual_ZN9QSettingsC1ERK7QStringS2_P7QObject(
    const QString *organization,
    const QString *application,
    QObject *parent) {
  return new CuteQSettings(*organization, *application, parent);
}

//  QSettings::QSettings(Scope scope, const QString &organization, const
//      QString &application, QObject *parent)
extern "C" Q_DECL_EXPORT
QSettings *ritual_ZN9QSettingsC1ENS_5ScopeERK7QStringS3_P7QObject(
    QSettings::Scope scope,
    const QString *organization,
    const QString *application,
    QObject *parent) {
  return new CuteQSettings(scope, *organization, *application, parent);
}

//  QSettings::QSettings(Format format, Scope scope, const QString
//      &organization, const QString &application, QObject *parent)
extern "C" Q_DECL_EXPORT
QSettings *ritual_ZN9QSettingsC1ENS_6FormatENS_5ScopeERK7QStringS4_P7QObject(
    QSettings::Format format,
    QSettings::Scope scope,
    const QString *organization,
    const QString *application,
    QObject *parent) {
  return new CuteQSettings(
      format,
      scope,
      *organization,
      *application,
      parent);
}

//  QSettings::QSettings(const QString &fileName, Format format, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QSettings *ritual_ZN9QSettingsC1ERK7QStringNS_6FormatEP7QObject(
    const QString *fileName,
    QSettings::Format format,
    QObject *parent) {
  return new CuteQSettings(*fileName, format, parent);
}

//  QSettings::QSettings(QObject *parent)
extern "C" Q_DECL_EXPORT
QSettings *ritual_ZN9QSettingsC1EP7QObject(QObject *parent) {
  return new CuteQSettings(parent);
}

//  QSettings::QSettings(Scope scope, QObject *parent)
extern "C" Q_DECL_EXPORT
QSettings *ritual_ZN9QSettingsC1ENS_5ScopeEP7QObject(
    QSettings::Scope scope,
    QObject *parent) {
  return new CuteQSettings(scope, parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQSettings final : public CuteQSettings {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQSettings(CuteEnd end)
      : CuteQSettings(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQSettings() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QSettings(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQSettings));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QSettings *ritual_cute_place_QSettings(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQSettings(
      reinterpret_cast<CutePlacedQSettings::CuteEnd>(end));
}

#if QT_CONFIG(settings)
//  QSettings::~QSettings()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSettingsD1Ev(QSettings *self) {
  delete self;
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  void QSettings::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSettings5clearEv(QSettings *self) {
  self->clear();
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  void QSettings::sync()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSettings4syncEv(QSettings *self) {
  self->sync();
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  Status QSettings::status() const
extern "C" Q_DECL_EXPORT
QSettings::Status ritual_ZNK9QSettings6statusEv(const QSettings *self) {
  return self->status();
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  bool QSettings::isAtomicSyncRequired() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QSettings20isAtomicSyncRequiredEv(const QSettings *self) {
  return self->isAtomicSyncRequired();
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  void QSettings::setAtomicSyncRequired(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSettings21setAtomicSyncRequiredEb(
    QSettings *self,
    bool enable) {
  self->setAtomicSyncRequired(enable);
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  void QSettings::beginGroup(QAnyStringView prefix)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSettings10beginGroupE14QAnyStringView(
    QSettings *self,
    const QString *prefix) {
  self->beginGroup(QAnyStringView(*prefix));
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  void QSettings::endGroup()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSettings8endGroupEv(QSettings *self) {
  self->endGroup();
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  QString QSettings::group() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9QSettings5groupEv(const QSettings *self) {
  return new QString(self->group());
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  int QSettings::beginReadArray(QAnyStringView prefix)
extern "C" Q_DECL_EXPORT
int ritual_ZN9QSettings14beginReadArrayE14QAnyStringView(
    QSettings *self,
    const QString *prefix) {
  return self->beginReadArray(QAnyStringView(*prefix));
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  void QSettings::beginWriteArray(QAnyStringView prefix, int size)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSettings15beginWriteArrayE14QAnyStringViewi(
    QSettings *self,
    const QString *prefix,
    int size) {
  self->beginWriteArray(QAnyStringView(*prefix), size);
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  void QSettings::endArray()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSettings8endArrayEv(QSettings *self) {
  self->endArray();
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  void QSettings::setArrayIndex(int i)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSettings13setArrayIndexEi(QSettings *self, int i) {
  self->setArrayIndex(i);
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  QStringList QSettings::allKeys() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK9QSettings7allKeysEv(const QSettings *self) {
  return new QList<QString>(self->allKeys());
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  QStringList QSettings::childKeys() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK9QSettings9childKeysEv(const QSettings *self) {
  return new QList<QString>(self->childKeys());
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  QStringList QSettings::childGroups() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK9QSettings11childGroupsEv(const QSettings *self) {
  return new QList<QString>(self->childGroups());
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  bool QSettings::isWritable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QSettings10isWritableEv(const QSettings *self) {
  return self->isWritable();
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  void QSettings::setValue(QAnyStringView key, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSettings8setValueE14QAnyStringViewRK8QVariant(
    QSettings *self,
    const QString *key,
    const QVariant *value) {
  self->setValue(QAnyStringView(*key), *value);
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  QVariant QSettings::value(QAnyStringView key, const QVariant
//      &defaultValue) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK9QSettings5valueE14QAnyStringViewRK8QVariant(
    const QSettings *self,
    const QString *key,
    const QVariant *defaultValue) {
  return new QVariant(self->value(QAnyStringView(*key), *defaultValue));
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  QVariant QSettings::value(QAnyStringView key) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK9QSettings5valueE14QAnyStringView(
    const QSettings *self,
    const QString *key) {
  return new QVariant(self->value(QAnyStringView(*key)));
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  void QSettings::remove(QAnyStringView key)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSettings6removeE14QAnyStringView(
    QSettings *self,
    const QString *key) {
  self->remove(QAnyStringView(*key));
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  bool QSettings::contains(QAnyStringView key) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QSettings8containsE14QAnyStringView(
    const QSettings *self,
    const QString *key) {
  return self->contains(QAnyStringView(*key));
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  void QSettings::setFallbacksEnabled(bool b)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSettings19setFallbacksEnabledEb(QSettings *self, bool b) {
  self->setFallbacksEnabled(b);
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  bool QSettings::fallbacksEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QSettings16fallbacksEnabledEv(const QSettings *self) {
  return self->fallbacksEnabled();
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  QString QSettings::fileName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9QSettings8fileNameEv(const QSettings *self) {
  return new QString(self->fileName());
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  Format QSettings::format() const
extern "C" Q_DECL_EXPORT
QSettings::Format ritual_ZNK9QSettings6formatEv(const QSettings *self) {
  return self->format();
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  Scope QSettings::scope() const
extern "C" Q_DECL_EXPORT
QSettings::Scope ritual_ZNK9QSettings5scopeEv(const QSettings *self) {
  return self->scope();
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  QString QSettings::organizationName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9QSettings16organizationNameEv(const QSettings *self) {
  return new QString(self->organizationName());
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  QString QSettings::applicationName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9QSettings15applicationNameEv(const QSettings *self) {
  return new QString(self->applicationName());
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  void QSettings::setDefaultFormat(Format format)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSettings16setDefaultFormatENS_6FormatE(
    QSettings::Format format) {
  QSettings::setDefaultFormat(format);
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  Format QSettings::defaultFormat()
extern "C" Q_DECL_EXPORT
QSettings::Format ritual_ZN9QSettings13defaultFormatEv() {
  return QSettings::defaultFormat();
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  void QSettings::setPath(Format format, Scope scope, const QString &path)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QSettings7setPathENS_6FormatENS_5ScopeERK7QString(
    QSettings::Format format,
    QSettings::Scope scope,
    const QString *path) {
  QSettings::setPath(format, scope, *path);
}
#endif  // QT_CONFIG(settings)

#if QT_CONFIG(settings)
//  Format QSettings::registerFormat(const QString &extension, ReadFunc
//      readFunc, WriteFunc writeFunc, Qt::CaseSensitivity caseSensitivity)
extern "C" Q_DECL_EXPORT
QSettings::Format ritual_ZN9QSettings14registerFormatERK7QStringPFbR9QIODeviceR4QMapIS0_8QVariantEEPFbS4_RKS7_EN2Qt15CaseSensitivityE(
    const QString *extension,
    void *readFunc,
    void *writeFunc,
    Qt::CaseSensitivity caseSensitivity) {
  return QSettings::registerFormat(
      *extension,
      reinterpret_cast<QSettings::ReadFunc>(readFunc),
      reinterpret_cast<QSettings::WriteFunc>(writeFunc),
      caseSensitivity);
}
#endif  // QT_CONFIG(settings)

//  bool QSettings::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QSettings5eventEP6QEvent(QSettings *self, QEvent *event) {
  return self->event(event);
}

//  a Python function taken by a CuteQSettings, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSettings(QSettings *self, const char *key, void *call) {
  return static_cast<CuteQSettings *>(self)->take(key, call);
}

//  the method list moc wrote for QSettings, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSettings() {
  return &QSettings::staticMetaObject;
}

//  bool QSettings::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN9QSettings5eventEP6QEvent(QSettings *self, QEvent *event) {
  return static_cast<OwnQSettings *>(self)->OwnQSettings::event(event);
}

#endif  // !defined(QT_NO_QOBJECT)
#endif  // QT_CONFIG(settings)
#endif  // QT_CONFIG(settings)
