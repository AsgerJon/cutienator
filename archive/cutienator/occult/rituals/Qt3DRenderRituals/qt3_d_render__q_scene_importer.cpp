//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qsceneimporter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qsceneimporter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A Qt3DRender::QSceneImporter that Python can take functions over in. Every Qt3DRender::QSceneImporter
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QSceneImporterCall0)(const void *, const QUrl *, int *);
typedef void (*CuteQt3DRender_QSceneImporterCall1)(const void *, const QByteArray *, const QString *, int *);
typedef bool (*CuteQt3DRender_QSceneImporterCall2)(const void *, const QList<QString> *, int *);
typedef void * (*CuteQt3DRender_QSceneImporterCall3)(const void *, const QString *, int *);
typedef void * (*CuteQt3DRender_QSceneImporterCall4)(const void *, const QString *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QSceneImporterCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QSceneImporterCall6)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QSceneImporterCall7)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QSceneImporterCall8)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QSceneImporterCall9)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QSceneImporterCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QSceneImporterCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DRender_QSceneImporter : public Qt3DRender::QSceneImporter {
public:
  using Qt3DRender::QSceneImporter::QSceneImporter;
  void *taken[12] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN10Qt3DRender14QSceneImporter9setSourceERK4QUrl")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10Qt3DRender14QSceneImporter7setDataERK10QByteArrayRK7QString")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10Qt3DRender14QSceneImporter21areFileTypesSupportedERK5QListI7QStringE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10Qt3DRender14QSceneImporter5sceneERK7QString")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10Qt3DRender14QSceneImporter4nodeERK7QString")) {
      taken[4] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void Qt3DRender::QSceneImporter::setSource(const QUrl &source)
  void setSource(const QUrl &source) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQt3DRender_QSceneImporterCall0 cuteCall = reinterpret_cast<CuteQt3DRender_QSceneImporterCall0>(taken[0]);
      cuteCall(this, &source, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void Qt3DRender::QSceneImporter::setData(const QByteArray &data,
  //      const QString &basePath)
  void setData(const QByteArray &data, const QString &basePath) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQt3DRender_QSceneImporterCall1 cuteCall = reinterpret_cast<CuteQt3DRender_QSceneImporterCall1>(taken[1]);
      cuteCall(this, &data, &basePath, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  bool Qt3DRender::QSceneImporter::areFileTypesSupported(const
  //      QStringList &extensions) const
  bool areFileTypesSupported(const QStringList &extensions) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQt3DRender_QSceneImporterCall2 cuteCall = reinterpret_cast<CuteQt3DRender_QSceneImporterCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &extensions, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  Qt3DCore::QEntity *Qt3DRender::QSceneImporter::scene(const QString
  //      &id)
  Qt3DCore::QEntity *scene(const QString &id) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQt3DRender_QSceneImporterCall3 cuteCall = reinterpret_cast<CuteQt3DRender_QSceneImporterCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, &id, &cuteHandled);
      if (cuteHandled) return static_cast<Qt3DCore::QEntity *>(cuteGiven);
    }
    return nullptr;
  }

  //  Qt3DCore::QEntity *Qt3DRender::QSceneImporter::node(const QString
  //      &id)
  Qt3DCore::QEntity *node(const QString &id) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQt3DRender_QSceneImporterCall4 cuteCall = reinterpret_cast<CuteQt3DRender_QSceneImporterCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, &id, &cuteHandled);
      if (cuteHandled) return static_cast<Qt3DCore::QEntity *>(cuteGiven);
    }
    return nullptr;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQt3DRender_QSceneImporterCall5 cuteCall = reinterpret_cast<CuteQt3DRender_QSceneImporterCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQt3DRender_QSceneImporterCall6 cuteCall = reinterpret_cast<CuteQt3DRender_QSceneImporterCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQt3DRender_QSceneImporterCall7 cuteCall = reinterpret_cast<CuteQt3DRender_QSceneImporterCall7>(taken[7]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQt3DRender_QSceneImporterCall8 cuteCall = reinterpret_cast<CuteQt3DRender_QSceneImporterCall8>(taken[8]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQt3DRender_QSceneImporterCall9 cuteCall = reinterpret_cast<CuteQt3DRender_QSceneImporterCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQt3DRender_QSceneImporterCall10 cuteCall = reinterpret_cast<CuteQt3DRender_QSceneImporterCall10>(taken[10]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQt3DRender_QSceneImporterCall11 cuteCall = reinterpret_cast<CuteQt3DRender_QSceneImporterCall11>(taken[11]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DRender::QSceneImporter::metaObject();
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
    return Qt3DRender::QSceneImporter::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DRender::QSceneImporter::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DRender14QSceneImporter10metaObjectEv(
    const Qt3DRender::QSceneImporter *self) {
  return self->metaObject();
}

//  void *Qt3DRender::QSceneImporter::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DRender14QSceneImporter11qt_metacastEPKc(
    Qt3DRender::QSceneImporter *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DRender::QSceneImporter::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DRender14QSceneImporter11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DRender::QSceneImporter *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DRender::QSceneImporter::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DRender14QSceneImporter2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DRender::QSceneImporter::tr(s, c, n));
}

//  Qt3DRender::QSceneImporter::~QSceneImporter()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender14QSceneImporterD1Ev(
    Qt3DRender::QSceneImporter *self) {
  delete self;
}

//  void Qt3DRender::QSceneImporter::setSource(const QUrl &source)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender14QSceneImporter9setSourceERK4QUrl(
    Qt3DRender::QSceneImporter *self,
    const QUrl *source) {
  self->setSource(*source);
}

//  void Qt3DRender::QSceneImporter::setData(const QByteArray &data, const
//      QString &basePath)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender14QSceneImporter7setDataERK10QByteArrayRK7QString(
    Qt3DRender::QSceneImporter *self,
    const QByteArray *data,
    const QString *basePath) {
  self->setData(*data, *basePath);
}

//  bool Qt3DRender::QSceneImporter::areFileTypesSupported(const QStringList
//      &extensions) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender14QSceneImporter21areFileTypesSupportedERK5QListI7QStringE(
    const Qt3DRender::QSceneImporter *self,
    const QList<QString> *extensions) {
  return self->areFileTypesSupported(*extensions);
}

//  Qt3DCore::QEntity *Qt3DRender::QSceneImporter::scene(const QString &id)
extern "C" Q_DECL_EXPORT
Qt3DCore::QEntity *ritual_ZN10Qt3DRender14QSceneImporter5sceneERK7QString(
    Qt3DRender::QSceneImporter *self,
    const QString *id) {
  return self->scene(*id);
}

//  Qt3DCore::QEntity *Qt3DRender::QSceneImporter::node(const QString &id)
extern "C" Q_DECL_EXPORT
Qt3DCore::QEntity *ritual_ZN10Qt3DRender14QSceneImporter4nodeERK7QString(
    Qt3DRender::QSceneImporter *self,
    const QString *id) {
  return self->node(*id);
}

//  ParserStatus Qt3DRender::QSceneImporter::status() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QSceneImporter::ParserStatus ritual_ZNK10Qt3DRender14QSceneImporter6statusEv(
    const Qt3DRender::QSceneImporter *self) {
  return self->status();
}

//  QStringList Qt3DRender::QSceneImporter::errors() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK10Qt3DRender14QSceneImporter6errorsEv(
    const Qt3DRender::QSceneImporter *self) {
  return new QList<QString>(self->errors());
}

//  void Qt3DRender::QSceneImporter::statusChanged(ParserStatus status)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender14QSceneImporter13statusChangedENS0_12ParserStatusE(
    Qt3DRender::QSceneImporter *self,
    Qt3DRender::QSceneImporter::ParserStatus status) {
  self->statusChanged(status);
}

//  void Qt3DRender::QSceneImporter::errorsChanged(const QStringList &errors)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender14QSceneImporter13errorsChangedERK5QListI7QStringE(
    Qt3DRender::QSceneImporter *self,
    const QList<QString> *errors) {
  self->errorsChanged(*errors);
}

//  void Qt3DRender::QSceneImporter::setStatus(ParserStatus status)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender14QSceneImporter9setStatusENS0_12ParserStatusE(
    Qt3DRender::QSceneImporter *self,
    Qt3DRender::QSceneImporter::ParserStatus status) {
  self->setStatus(status);
}

//  void Qt3DRender::QSceneImporter::logError(const QString &error)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender14QSceneImporter8logErrorERK7QString(
    Qt3DRender::QSceneImporter *self,
    const QString *error) {
  self->logError(*error);
}

//  void Qt3DRender::QSceneImporter::logInfo(const QString &info)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender14QSceneImporter7logInfoERK7QString(
    Qt3DRender::QSceneImporter *self,
    const QString *info) {
  self->logInfo(*info);
}

//  a Python function taken by a CuteQt3DRender_QSceneImporter, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QSceneImporter(
    Qt3DRender::QSceneImporter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QSceneImporter *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DRender::QSceneImporter, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DRender_QSceneImporter() {
  return &Qt3DRender::QSceneImporter::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member ParserStatus Qt3DRender::QSceneImporter::m_status
extern "C" Q_DECL_EXPORT
Qt3DRender::QSceneImporter::ParserStatus ritual_get_10Qt3DRender14QSceneImporter8m_status(
    Qt3DRender::QSceneImporter *self) {
  return self->m_status;
}

//  writes the data member ParserStatus Qt3DRender::QSceneImporter::m_status
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender14QSceneImporter8m_status(
    Qt3DRender::QSceneImporter *self,
    Qt3DRender::QSceneImporter::ParserStatus value) {
  self->m_status = value;
}

//  reads the data member QStringList Qt3DRender::QSceneImporter::m_errors
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_10Qt3DRender14QSceneImporter8m_errors(
    Qt3DRender::QSceneImporter *self) {
  return &self->m_errors;
}

//  writes the data member QStringList Qt3DRender::QSceneImporter::m_errors
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender14QSceneImporter8m_errors(
    Qt3DRender::QSceneImporter *self,
    const QList<QString> *value) {
  self->m_errors = *value;
}

//  QList<Qt3DRender::QSceneImporter *>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QSceneImporter *> *ritual_list_make_Qt3DRender__QSceneImporter_ptr() {
  return new QList<Qt3DRender::QSceneImporter *>();
}

//  void QList<Qt3DRender::QSceneImporter *>::append(const
//      Qt3DRender::QSceneImporter * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DRender__QSceneImporter_ptr(
    QList<Qt3DRender::QSceneImporter *> *self,
    Qt3DRender::QSceneImporter *element) {
  self->append(element);
}

//  qsizetype QList<Qt3DRender::QSceneImporter *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DRender__QSceneImporter_ptr(
    const QList<Qt3DRender::QSceneImporter *> *self) {
  return self->size();
}

//  const Qt3DRender::QSceneImporter * &QList<Qt3DRender::QSceneImporter
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DRender::QSceneImporter *ritual_list_at_Qt3DRender__QSceneImporter_ptr(
    const QList<Qt3DRender::QSceneImporter *> *self,
    long long index) {
  return self->at(index);
}

//  QList<Qt3DRender::QSceneImporter *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DRender__QSceneImporter_ptr(
    QList<Qt3DRender::QSceneImporter *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  Qt3DRender::QSceneImporter::QSceneImporter()
extern "C" Q_DECL_EXPORT
Qt3DRender::QSceneImporter *ritual_ZN10Qt3DRender14QSceneImporterC1Ev() {
  return new CuteQt3DRender_QSceneImporter();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<Qt3DRender::QSceneImporter *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DRender__QSceneImporter_ptr() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DRender::QSceneImporter *>>());
}

//  the QMetaSequence of QList<Qt3DRender::QSceneImporter *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DRender__QSceneImporter_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DRender::QSceneImporter *>>());
}
