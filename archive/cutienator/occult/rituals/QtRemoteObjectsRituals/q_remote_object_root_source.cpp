//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectsource_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qremoteobjectsource_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qremoteobjectsourceio_p.h>
#include <QtRemoteObjects/private/qremoteobjectpacket_p.h>
#include <QtRemoteObjects/private/qremoteobjectsource_p.h>
#include <QtRemoteObjects/private/qremoteobjectnode_p.h>
#include <QtRemoteObjects/qremoteobjectpendingcall.h>
#include <QtRemoteObjects/qtremoteobjectglobal.h>
#include <QtRemoteObjects/private/qconnection_local_backend_p.h>
#include <QtCore/qstringlist.h>
#include <QtRemoteObjects/qremoteobjectsource.h>
#include <QtRemoteObjects/private/qremoteobjectsource_p.h>
#include <QtRemoteObjects/qremoteobjectnode.h>
#include <QtRemoteObjects/qremoteobjectdynamicreplica.h>
#include <QtRemoteObjects/private/qconnectionfactories_p.h>
#include <QtRemoteObjects/private/qremoteobjectsourceio_p.h>
#include <QtRemoteObjects/private/qremoteobjectabstractitemmodeladapter_p.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qvarlengtharray.h>
#include <QtCore/qabstractitemmodel.h>
#include <algorithm>
#include <iterator>
#include <QtCore/qloggingcategory.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace QRemoteObjectStringLiterals;

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectsourceio.cpp, line 104, as _ZN21QRemoteObjectSourceIo14registerSourceEP23QRemoteObjectSourceBase
inline void QRemoteObjectSourceIo::registerSource(QRemoteObjectSourceBase *source)
{
    Q_ASSERT(source);
    const QString &name = source->name();
    m_sourceObjects[name] = source;
    if (source->isRoot()) {
        QRemoteObjectRootSource *root = static_cast<QRemoteObjectRootSource *>(source);
        qRODebug(this) << "Registering" << name;
        m_sourceRoots[name] = root;
        m_objectToSourceMap[source->m_object] = root;
        if (serverAddress().isValid()) {
            const auto &type = source->m_api->typeName();
            emit remoteObjectAdded(qMakePair(name, QRemoteObjectSourceLocationInfo(type, serverAddress())));
        }
    }
}

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectsource.cpp, line 354, as _ZN23QRemoteObjectRootSourceD2Ev
inline QRemoteObjectRootSource::~QRemoteObjectRootSource()
{
    for (const auto &it : std::as_const(m_children)) {
        // We used QPointers for m_children because we don't control the lifetime of child QObjects
        // Since the this/source QObject's parent is the referenced QObject, it could have already
        // been deleted
        delete it.data();
    }
    d->m_sourceIo->unregisterSource(this);
    // removeListener tries to modify d->m_listeners, this is O(N²),
    // so clear d->m_listeners prior to calling unregister (consume loop).
    // We can do this, because we don't care about the return value of removeListener() here.
    const auto listeners = std::exchange(d->m_listeners, {});
    for (QtROIoDeviceBase *io : listeners) {
        removeListener(io, true);
    }
    delete d;
}

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectsource.cpp, line 514, as _ZN23QRemoteObjectSourceBase11qt_metacallEN11QMetaObject4CallEiPPv
inline int QRemoteObjectSourceBase::qt_metacall(QMetaObject::Call call, int methodId, void **a)
{
    methodId = QObject::qt_metacall(call, methodId, a);
    if (methodId < 0)
        return methodId;

    if (call == QMetaObject::InvokeMetaMethod)
        handleMetaCall(methodId, call, a);

    return -1;
}

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectsource.cpp, line 655, as _ZN23QRemoteObjectSourceBase7PrivateC1EP21QRemoteObjectSourceIoP23QRemoteObjectRootSource
inline QRemoteObjectSourceBase::Private::Private(QRemoteObjectSourceIo *io, QRemoteObjectRootSource *root)
    : m_sourceIo(io), codec(io->m_codec.data()), isDynamic(false), root(root)
{
}

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectsource.cpp, line 165, as _ZN23QRemoteObjectSourceBaseC2EP7QObjectPNS_7PrivateEPK12SourceApiMapS1_
inline QRemoteObjectSourceBase::QRemoteObjectSourceBase(QObject *obj, Private *d, const SourceApiMap *api,
                                                 QObject *adapter)
    : QObject(obj),
      m_object(obj),
      m_adapter(adapter),
      m_api(api),
      d(d)
{
    if (!obj) {
        qCWarning(QT_REMOTEOBJECT) << "QRemoteObjectSourceBase: Cannot replicate a NULL object" << m_api->name();
        return;
    }

    setConnections();

    const auto nChildren = api->m_models.size() + api->m_subclasses.size();
    if (nChildren > 0) {
        QList<int> roles;
        const int numProperties = api->propertyCount();
        int modelIndex = 0, subclassIndex = 0;
        for (int i = 0; i < numProperties; ++i) {
            if (api->isAdapterProperty(i))
                continue;
            const int index = api->sourcePropertyIndex(i);
            const auto property = m_object->metaObject()->property(index);
            const auto metaType = property.metaType();
            if (metaType.flags().testFlag(QMetaType::PointerToQObject)) {
                auto propertyMeta = metaType.metaObject();
                QObject *child = property.read(m_object).value<QObject *>();
                const QMetaObject *meta = child ? child->metaObject() : propertyMeta;
                if (!meta)
                    continue;
                if (meta->inherits(&QAbstractItemModel::staticMetaObject)) {
                    const auto modelInfo = api->m_models.at(modelIndex++);
                    QAbstractItemModel *model = qobject_cast<QAbstractItemModel *>(child);
                    QAbstractItemAdapterSourceAPI<QAbstractItemModel, QAbstractItemModelSourceAdapter> *modelApi =
                        new QAbstractItemAdapterSourceAPI<QAbstractItemModel, QAbstractItemModelSourceAdapter>(modelInfo.name);
                    if (!model)
                        m_children.insert(i, new QRemoteObjectSource(nullptr, d, modelApi, nullptr, api->name()));
                    else {
                        roles.clear();
                        const auto knownRoles = model->roleNames();
                        const auto modelInfoRoles = modelInfo.roles.split('|');
                        for (const auto &role : modelInfoRoles) {
                            if (role.isEmpty())
                                continue;
                            const int roleIndex = knownRoles.key(role, -1);
                            if (roleIndex == -1) {
                                qCWarning(QT_REMOTEOBJECT) << "Invalid role" << role << "for model" << model->metaObject()->className();
                                qCWarning(QT_REMOTEOBJECT) << "  known roles:" << knownRoles;
                            } else
                                roles << roleIndex;
                        }
                        auto adapter = new QAbstractItemModelSourceAdapter(model, nullptr,
                                                                           roles.isEmpty() ? knownRoles.keys().toVector() : roles);
                        m_children.insert(i, new QRemoteObjectSource(model, d, modelApi, adapter, api->name()));
                    }
                } else {
                    const auto classApi = api->m_subclasses.at(subclassIndex++);
                    m_children.insert(i, new QRemoteObjectSource(child, d, classApi, nullptr, api->name()));
                }
            }
        }
    }
}

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectsource.cpp, line 248, as _ZN23QRemoteObjectSourceBaseD2Ev
inline QRemoteObjectSourceBase::~QRemoteObjectSourceBase()
{
    delete m_api;
}

//  from ../qtremoteobjects/src/remoteobjects/qtremoteobjectglobal.cpp, line 13, as _Z15QT_REMOTEOBJECTv
inline const QLoggingCategory &QT_REMOTEOBJECT()
{
    static const QLoggingCategory category("qt.remoteobjects", QtWarningMsg);
    return category;
}
//  -----------------------------------------------------------------------

//  A QRemoteObjectRootSource that Python can take functions over in. Every QRemoteObjectRootSource
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQRemoteObjectRootSourceCall0)(const void *, int *);
typedef QString * (*CuteQRemoteObjectRootSourceCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRemoteObjectRootSourceCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRemoteObjectRootSourceCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectRootSourceCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectRootSourceCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectRootSourceCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectRootSourceCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectRootSourceCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQRemoteObjectRootSource : public QRemoteObjectRootSource {
public:
  using QRemoteObjectRootSource::QRemoteObjectRootSource;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK23QRemoteObjectSourceBase6isRootEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK23QRemoteObjectSourceBase4nameEv")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  bool QRemoteObjectRootSource::isRoot() const
  bool isRoot() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQRemoteObjectRootSourceCall0 call = reinterpret_cast<CuteQRemoteObjectRootSourceCall0>(taken[0]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QRemoteObjectRootSource::isRoot();
  }

  //  QString QRemoteObjectRootSource::name() const
  QString name() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQRemoteObjectRootSourceCall1 call = reinterpret_cast<CuteQRemoteObjectRootSourceCall1>(taken[1]);
      QString * given = call(this, &handled);
      if (handled && given) {
        QString back(*given);
        delete given;
        return back;
      }
    }
    return QRemoteObjectRootSource::name();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQRemoteObjectRootSourceCall2 call = reinterpret_cast<CuteQRemoteObjectRootSourceCall2>(taken[2]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQRemoteObjectRootSourceCall3 call = reinterpret_cast<CuteQRemoteObjectRootSourceCall3>(taken[3]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQRemoteObjectRootSourceCall4 call = reinterpret_cast<CuteQRemoteObjectRootSourceCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQRemoteObjectRootSourceCall5 call = reinterpret_cast<CuteQRemoteObjectRootSourceCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQRemoteObjectRootSourceCall6 call = reinterpret_cast<CuteQRemoteObjectRootSourceCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQRemoteObjectRootSourceCall7 call = reinterpret_cast<CuteQRemoteObjectRootSourceCall7>(taken[7]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      CuteQRemoteObjectRootSourceCall8 call = reinterpret_cast<CuteQRemoteObjectRootSourceCall8>(taken[8]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)
};

//  QRemoteObjectRootSource::~QRemoteObjectRootSource()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QRemoteObjectRootSourceD1Ev(QRemoteObjectRootSource *self) {
  delete self;
}

//  bool QRemoteObjectRootSource::isRoot() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QRemoteObjectRootSource6isRootEv(
    const QRemoteObjectRootSource *self) {
  return self->isRoot();
}

//  QString QRemoteObjectRootSource::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK23QRemoteObjectRootSource4nameEv(
    const QRemoteObjectRootSource *self) {
  return new QString(self->name());
}

//  a Python function taken by a CuteQRemoteObjectRootSource, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRemoteObjectRootSource(
    QRemoteObjectRootSource *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRemoteObjectRootSource *>(self)->take(key, call);
}

//  the method list moc wrote for QRemoteObjectRootSource, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QRemoteObjectRootSource() {
  return &QRemoteObjectRootSource::staticMetaObject;
}

//  bool QRemoteObjectRootSource::isRoot() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK23QRemoteObjectRootSource6isRootEv(
    const QRemoteObjectRootSource *self) {
  return self->QRemoteObjectRootSource::isRoot();
}

//  QString QRemoteObjectRootSource::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK23QRemoteObjectRootSource4nameEv(
    const QRemoteObjectRootSource *self) {
  return new QString(self->QRemoteObjectRootSource::name());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString QRemoteObjectRootSource::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QRemoteObjectRootSource6m_name(
    QRemoteObjectRootSource *self) {
  return new QString(self->m_name);
}

//  writes the data member QString QRemoteObjectRootSource::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_23QRemoteObjectRootSource6m_name(
    QRemoteObjectRootSource *self,
    const QString *value) {
  self->m_name = *value;
}

//  Added by hand on 2026-11-30: the rituals of QMap<QString,
//  QRemoteObjectRootSource *>, which the cute class calls; written as the
//  generator writes those of other maps.
#include <QtCore/qmap.h>
#include <iterator>

//  QMap<QString, QRemoteObjectRootSource *>: QMap<QString, QRemoteObjectRootSource *>()
extern "C" Q_DECL_EXPORT
QMap<QString, QRemoteObjectRootSource *> *ritual_map_make_QMap_QString_QRemoteObjectRootSource_ptr() {
  return new QMap<QString, QRemoteObjectRootSource *>();
}

//  QMap<QString, QRemoteObjectRootSource *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_QString_QRemoteObjectRootSource_ptr(
    QMap<QString, QRemoteObjectRootSource *> *self,
    const QString *key,
    QRemoteObjectRootSource *value) {
  self->insert(*key, value);
}

//  QMap<QString, QRemoteObjectRootSource *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_QString_QRemoteObjectRootSource_ptr(
    const QMap<QString, QRemoteObjectRootSource *> *self) {
  return self->size();
}

//  QMap<QString, QRemoteObjectRootSource *>: the key at a place
extern "C" Q_DECL_EXPORT
QString * ritual_map_key_QMap_QString_QRemoteObjectRootSource_ptr(
    const QMap<QString, QRemoteObjectRootSource *> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QMap<QString, QRemoteObjectRootSource *>: the value at a place
extern "C" Q_DECL_EXPORT
QRemoteObjectRootSource *ritual_map_value_QMap_QString_QRemoteObjectRootSource_ptr(
    const QMap<QString, QRemoteObjectRootSource *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QMap<QString, QRemoteObjectRootSource *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_QString_QRemoteObjectRootSource_ptr(
    const QMap<QString, QRemoteObjectRootSource *> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QMap<QString, QRemoteObjectRootSource *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QRemoteObjectRootSource *ritual_map_get_QMap_QString_QRemoteObjectRootSource_ptr(
    const QMap<QString, QRemoteObjectRootSource *> *self,
    const QString *key) {
  return self->value(*key);
}

//  QMap<QString, QRemoteObjectRootSource *>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_QString_QRemoteObjectRootSource_ptr(QMap<QString, QRemoteObjectRootSource *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qhash.h>

//  QHash<QObject *, QRemoteObjectRootSource *>: QHash<QObject *,
//      QRemoteObjectRootSource *>()
extern "C" Q_DECL_EXPORT
QHash<QObject *, QRemoteObjectRootSource *> *ritual_map_make_QHash_QObject_ptr_QRemoteObjectRootSource_ptr() {
  return new QHash<QObject *, QRemoteObjectRootSource *>();
}

//  QHash<QObject *, QRemoteObjectRootSource *>: insert(const Key &key, const
//      T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QObject_ptr_QRemoteObjectRootSource_ptr(
    QHash<QObject *, QRemoteObjectRootSource *> *self,
    QObject *key,
    QRemoteObjectRootSource *value) {
  self->insert(key, value);
}

//  QHash<QObject *, QRemoteObjectRootSource *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QObject_ptr_QRemoteObjectRootSource_ptr(
    const QHash<QObject *, QRemoteObjectRootSource *> *self) {
  return self->size();
}

//  QHash<QObject *, QRemoteObjectRootSource *>: the key at a place
extern "C" Q_DECL_EXPORT
QObject *ritual_map_key_QHash_QObject_ptr_QRemoteObjectRootSource_ptr(
    const QHash<QObject *, QRemoteObjectRootSource *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QObject *, QRemoteObjectRootSource *>: the value at a place
extern "C" Q_DECL_EXPORT
QRemoteObjectRootSource *ritual_map_value_QHash_QObject_ptr_QRemoteObjectRootSource_ptr(
    const QHash<QObject *, QRemoteObjectRootSource *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QObject *, QRemoteObjectRootSource *>: contains(const Key &key)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QObject_ptr_QRemoteObjectRootSource_ptr(
    const QHash<QObject *, QRemoteObjectRootSource *> *self,
    QObject *key) {
  return self->contains(key);
}

//  QHash<QObject *, QRemoteObjectRootSource *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QRemoteObjectRootSource *ritual_map_get_QHash_QObject_ptr_QRemoteObjectRootSource_ptr(
    const QHash<QObject *, QRemoteObjectRootSource *> *self,
    QObject *key) {
  return self->value(key);
}

//  QHash<QObject *, QRemoteObjectRootSource *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QObject_ptr_QRemoteObjectRootSource_ptr(
    QHash<QObject *, QRemoteObjectRootSource *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHash<QObject *, QRemoteObjectRootSource *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QObject_ptr_QRemoteObjectRootSource_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QObject *, QRemoteObjectRootSource *>>());
}

//  the QMetaAssociation of QHash<QObject *, QRemoteObjectRootSource *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QObject_ptr_QRemoteObjectRootSource_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QObject *, QRemoteObjectRootSource *>>());
}

//  the QMetaType of QMap<QString, QRemoteObjectRootSource *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_QString_QRemoteObjectRootSource_ptr() {
  return new QMetaType(QMetaType::fromType<QMap<QString, QRemoteObjectRootSource *>>());
}

//  the QMetaAssociation of QMap<QString, QRemoteObjectRootSource *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_QString_QRemoteObjectRootSource_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<QString, QRemoteObjectRootSource *>>());
}
