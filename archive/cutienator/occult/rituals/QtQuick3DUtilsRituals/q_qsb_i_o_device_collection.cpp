//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qqsbcollection_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qqsbcollection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <cstring>

//  A QQsbIODeviceCollection that Python can take functions over in. Every QQsbIODeviceCollection
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QSet<QQsbCollection::Entry> * (*CuteQQsbIODeviceCollectionCall0)(const void *, int *);
typedef const QQsbCollection::Entry * (*CuteQQsbIODeviceCollectionCall1)(const void *, const QByteArray *, const QQsbCollection::EntryDesc *, int *);
typedef bool (*CuteQQsbIODeviceCollectionCall2)(const void *, const QQsbCollection::Entry *, QQsbCollection::EntryDesc *, int *);
class CuteQQsbIODeviceCollection : public QQsbIODeviceCollection {
public:
  using QQsbIODeviceCollection::QQsbIODeviceCollection;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK14QQsbCollection16availableEntriesEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQsbCollection8addEntryERK10QByteArrayRKNS_9EntryDescE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQsbCollection12extractEntryENS_5EntryERNS_9EntryDescE")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  EntryMap QQsbIODeviceCollection::availableEntries() const
  QQsbCollection::EntryMap availableEntries() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQsbIODeviceCollectionCall0 cuteCall = reinterpret_cast<CuteQQsbIODeviceCollectionCall0>(taken[0]);
      const QSet<QQsbCollection::Entry> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQsbIODeviceCollection::availableEntries();
  }

  //  Entry QQsbIODeviceCollection::addEntry(const QByteArray &key, const
  //      EntryDesc &entryDesc)
  QQsbCollection::Entry addEntry(
      const QByteArray &key,
      const QQsbCollection::EntryDesc &entryDesc) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQsbIODeviceCollectionCall1 cuteCall = reinterpret_cast<CuteQQsbIODeviceCollectionCall1>(taken[1]);
      const QQsbCollection::Entry * cuteGiven = cuteCall(this, &key, &entryDesc, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQsbIODeviceCollection::addEntry(key, entryDesc);
  }

  //  bool QQsbIODeviceCollection::extractEntry(Entry entry, EntryDesc
  //      &entryDesc)
  bool extractEntry(
      QQsbCollection::Entry entry,
      QQsbCollection::EntryDesc &entryDesc) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQsbIODeviceCollectionCall2 cuteCall = reinterpret_cast<CuteQQsbIODeviceCollectionCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &entry, &entryDesc, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQsbIODeviceCollection::extractEntry(entry, entryDesc);
  }
};

//  QQsbIODeviceCollection::QQsbIODeviceCollection(const QString &filePath)
extern "C" Q_DECL_EXPORT
QQsbIODeviceCollection *ritual_ZN22QQsbIODeviceCollectionC1ERK7QString(
    const QString *filePath) {
  return new CuteQQsbIODeviceCollection(*filePath);
}

//  QQsbIODeviceCollection::QQsbIODeviceCollection(QIODevice &dev)
extern "C" Q_DECL_EXPORT
QQsbIODeviceCollection *ritual_ZN22QQsbIODeviceCollectionC1ER9QIODevice(
    QIODevice *dev) {
  return new CuteQQsbIODeviceCollection(*dev);
}

//  QQsbIODeviceCollection::~QQsbIODeviceCollection()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQsbIODeviceCollectionD1Ev(QQsbIODeviceCollection *self) {
  delete self;
}

//  bool QQsbIODeviceCollection::map(MapMode mode)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQsbIODeviceCollection3mapENS_7MapModeE(
    QQsbIODeviceCollection *self,
    QQsbIODeviceCollection::MapMode mode) {
  return self->map(mode);
}

//  void QQsbIODeviceCollection::unmap()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQsbIODeviceCollection5unmapEv(
    QQsbIODeviceCollection *self) {
  self->unmap();
}

//  EntryMap QQsbIODeviceCollection::availableEntries() const
extern "C" Q_DECL_EXPORT
QQsbCollection::EntryMap *ritual_ZNK22QQsbIODeviceCollection16availableEntriesEv(
    const QQsbIODeviceCollection *self) {
  return new QQsbCollection::EntryMap(self->availableEntries());
}

//  Entry QQsbIODeviceCollection::addEntry(const QByteArray &key, const
//      EntryDesc &entryDesc)
extern "C" Q_DECL_EXPORT
QQsbCollection::Entry *ritual_ZN22QQsbIODeviceCollection8addEntryERK10QByteArrayRKN14QQsbCollection9EntryDescE(
    QQsbIODeviceCollection *self,
    const QByteArray *key,
    const QQsbCollection::EntryDesc *entryDesc) {
  return new QQsbCollection::Entry(self->addEntry(*key, *entryDesc));
}

//  bool QQsbIODeviceCollection::extractEntry(Entry entry, EntryDesc
//      &entryDesc)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQsbIODeviceCollection12extractEntryEN14QQsbCollection5EntryERNS0_9EntryDescE(
    QQsbIODeviceCollection *self,
    const QQsbCollection::Entry *entry,
    QQsbCollection::EntryDesc *entryDesc) {
  return self->extractEntry(*entry, *entryDesc);
}

//  void QQsbIODeviceCollection::dumpInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQsbIODeviceCollection8dumpInfoEv(
    QQsbIODeviceCollection *self) {
  self->dumpInfo();
}

//  void QQsbIODeviceCollection::dumpInfo(const QString &device)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQsbIODeviceCollection8dumpInfoERK7QString(
    const QString *device) {
  QQsbIODeviceCollection::dumpInfo(*device);
}

//  void QQsbIODeviceCollection::dumpInfo(QIODevice &device)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQsbIODeviceCollection8dumpInfoER9QIODevice(
    QIODevice *device) {
  QQsbIODeviceCollection::dumpInfo(*device);
}

//  a Python function taken by a CuteQQsbIODeviceCollection, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQsbIODeviceCollection(
    QQsbIODeviceCollection *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQsbIODeviceCollection *>(self)->take(key, call);
}

//  Entry QQsbIODeviceCollection::addEntry(const QByteArray &key, const
//      EntryDesc &entryDesc)
extern "C" Q_DECL_EXPORT
QQsbCollection::Entry *ritual_own_ZN22QQsbIODeviceCollection8addEntryERK10QByteArrayRKN14QQsbCollection9EntryDescE(
    QQsbIODeviceCollection *self,
    const QByteArray *key,
    const QQsbCollection::EntryDesc *entryDesc) {
  return new QQsbCollection::Entry(
      self->QQsbIODeviceCollection::addEntry(
          *key,
          *entryDesc));
}

//  a QQsbCollection::EntryMap a ritual of QQsbIODeviceCollection gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQsbIODeviceCollection__QQsbCollection_EntryMap(
    QQsbCollection::EntryMap *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QIODevice & QQsbIODeviceCollection::device
extern "C" Q_DECL_EXPORT
QIODevice *ritual_get_22QQsbIODeviceCollection6device(
    QQsbIODeviceCollection *self) {
  return &(self->device);
}

//  reads the data member DeviceOwner QQsbIODeviceCollection::devOwner
extern "C" Q_DECL_EXPORT
QQsbIODeviceCollection::DeviceOwner ritual_get_22QQsbIODeviceCollection8devOwner(
    QQsbIODeviceCollection *self) {
  return self->devOwner;
}

//  writes the data member DeviceOwner QQsbIODeviceCollection::devOwner
extern "C" Q_DECL_EXPORT
void ritual_set_22QQsbIODeviceCollection8devOwner(
    QQsbIODeviceCollection *self,
    QQsbIODeviceCollection::DeviceOwner value) {
  self->devOwner = value;
}

//  reads the data member quint8 QQsbIODeviceCollection::version
extern "C" Q_DECL_EXPORT
quint8 ritual_get_22QQsbIODeviceCollection7version(
    QQsbIODeviceCollection *self) {
  return self->version;
}

//  writes the data member quint8 QQsbIODeviceCollection::version
extern "C" Q_DECL_EXPORT
void ritual_set_22QQsbIODeviceCollection7version(
    QQsbIODeviceCollection *self,
    quint8 value) {
  self->version = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  bool QQsbIODeviceCollection::extractEntry(Entry entry, EntryDesc
//      &entryDesc)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN22QQsbIODeviceCollection12extractEntryEN14QQsbCollection5EntryERNS0_9EntryDescE(
    QQsbIODeviceCollection *self,
    const QQsbCollection::Entry *entry,
    QQsbCollection::EntryDesc *entryDesc) {
  return self->QQsbIODeviceCollection::extractEntry(*entry, *entryDesc);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  EntryMap QQsbIODeviceCollection::availableEntries() const
extern "C" Q_DECL_EXPORT
QSet<QQsbCollection::Entry> *ritual_own_ZNK22QQsbIODeviceCollection16availableEntriesEv(
    const QQsbIODeviceCollection *self) {
  return new QSet<QQsbCollection::Entry>(
      self->QQsbIODeviceCollection::availableEntries());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  reads the data member EntryMap QQsbIODeviceCollection::entries
extern "C" Q_DECL_EXPORT
QSet<QQsbCollection::Entry> *ritual_get_22QQsbIODeviceCollection7entries(
    QQsbIODeviceCollection *self) {
  return &self->entries;
}

//  writes the data member EntryMap QQsbIODeviceCollection::entries
extern "C" Q_DECL_EXPORT
void ritual_set_22QQsbIODeviceCollection7entries(
    QQsbIODeviceCollection *self,
    const QSet<QQsbCollection::Entry> *value) {
  self->entries = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQsbIODeviceCollection, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQsbIODeviceCollection() {
  return new QMetaType(QMetaType::fromType<QQsbIODeviceCollection>());
}
