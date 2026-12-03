//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qsceneexporter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/6.12.0/Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/6.12.0/Qt3DRender/private/qsceneexporter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A Qt3DRender::QSceneExporter that Python can take functions over in. Every Qt3DRender::QSceneExporter
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQt3DRender_QSceneExporterCall0)(const void *, Qt3DCore::QEntity *, const QString *, const QString *, const QHash<QString, QVariant> *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QSceneExporterCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QSceneExporterCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QSceneExporterCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QSceneExporterCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QSceneExporterCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QSceneExporterCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QSceneExporterCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DRender_QSceneExporter : public Qt3DRender::QSceneExporter {
public:
  using Qt3DRender::QSceneExporter::QSceneExporter;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN10Qt3DRender14QSceneExporter11exportSceneEPN8Qt3DCore7QEntityERK7QStringS6_RK5QHashIS4_8QVariantE")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  bool Qt3DRender::QSceneExporter::exportScene(Qt3DCore::QEntity
  //      *sceneRoot, const QString &outDir, const QString &exportName,
  //      const QVariantHash &options)
  bool exportScene(
      Qt3DCore::QEntity *sceneRoot,
      const QString &outDir,
      const QString &exportName,
      const QVariantHash &options) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQt3DRender_QSceneExporterCall0 cuteCall = reinterpret_cast<CuteQt3DRender_QSceneExporterCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, sceneRoot, &outDir, &exportName, &options, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQt3DRender_QSceneExporterCall1 cuteCall = reinterpret_cast<CuteQt3DRender_QSceneExporterCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQt3DRender_QSceneExporterCall2 cuteCall = reinterpret_cast<CuteQt3DRender_QSceneExporterCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQt3DRender_QSceneExporterCall3 cuteCall = reinterpret_cast<CuteQt3DRender_QSceneExporterCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQt3DRender_QSceneExporterCall4 cuteCall = reinterpret_cast<CuteQt3DRender_QSceneExporterCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQt3DRender_QSceneExporterCall5 cuteCall = reinterpret_cast<CuteQt3DRender_QSceneExporterCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQt3DRender_QSceneExporterCall6 cuteCall = reinterpret_cast<CuteQt3DRender_QSceneExporterCall6>(taken[6]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQt3DRender_QSceneExporterCall7 cuteCall = reinterpret_cast<CuteQt3DRender_QSceneExporterCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DRender::QSceneExporter::metaObject();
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
    return Qt3DRender::QSceneExporter::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DRender::QSceneExporter::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DRender14QSceneExporter10metaObjectEv(
    const Qt3DRender::QSceneExporter *self) {
  return self->metaObject();
}

//  void *Qt3DRender::QSceneExporter::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DRender14QSceneExporter11qt_metacastEPKc(
    Qt3DRender::QSceneExporter *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DRender::QSceneExporter::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DRender14QSceneExporter11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DRender::QSceneExporter *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DRender::QSceneExporter::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DRender14QSceneExporter2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DRender::QSceneExporter::tr(s, c, n));
}

//  Qt3DRender::QSceneExporter::~QSceneExporter()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender14QSceneExporterD1Ev(
    Qt3DRender::QSceneExporter *self) {
  delete self;
}

//  bool Qt3DRender::QSceneExporter::exportScene(Qt3DCore::QEntity
//      *sceneRoot, const QString &outDir, const QString &exportName, const
//      QVariantHash &options)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10Qt3DRender14QSceneExporter11exportSceneEPN8Qt3DCore7QEntityERK7QStringS6_RK5QHashIS4_8QVariantE(
    Qt3DRender::QSceneExporter *self,
    Qt3DCore::QEntity *sceneRoot,
    const QString *outDir,
    const QString *exportName,
    const QHash<QString, QVariant> *options) {
  return self->exportScene(sceneRoot, *outDir, *exportName, *options);
}

//  QStringList Qt3DRender::QSceneExporter::errors() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK10Qt3DRender14QSceneExporter6errorsEv(
    const Qt3DRender::QSceneExporter *self) {
  return new QList<QString>(self->errors());
}

//  void Qt3DRender::QSceneExporter::errorsChanged(const QStringList &errors)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender14QSceneExporter13errorsChangedERK5QListI7QStringE(
    Qt3DRender::QSceneExporter *self,
    const QList<QString> *errors) {
  self->errorsChanged(*errors);
}

//  void Qt3DRender::QSceneExporter::logError(const QString &error)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender14QSceneExporter8logErrorERK7QString(
    Qt3DRender::QSceneExporter *self,
    const QString *error) {
  self->logError(*error);
}

//  void Qt3DRender::QSceneExporter::logInfo(const QString &info)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender14QSceneExporter7logInfoERK7QString(
    Qt3DRender::QSceneExporter *self,
    const QString *info) {
  self->logInfo(*info);
}

//  a Python function taken by a CuteQt3DRender_QSceneExporter, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QSceneExporter(
    Qt3DRender::QSceneExporter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QSceneExporter *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DRender::QSceneExporter, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DRender_QSceneExporter() {
  return &Qt3DRender::QSceneExporter::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QStringList Qt3DRender::QSceneExporter::m_errors
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_10Qt3DRender14QSceneExporter8m_errors(
    Qt3DRender::QSceneExporter *self) {
  return &self->m_errors;
}

//  writes the data member QStringList Qt3DRender::QSceneExporter::m_errors
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender14QSceneExporter8m_errors(
    Qt3DRender::QSceneExporter *self,
    const QList<QString> *value) {
  self->m_errors = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  Qt3DRender::QSceneExporter::QSceneExporter()
extern "C" Q_DECL_EXPORT
Qt3DRender::QSceneExporter *ritual_ZN10Qt3DRender14QSceneExporterC1Ev() {
  return new CuteQt3DRender_QSceneExporter();
}
