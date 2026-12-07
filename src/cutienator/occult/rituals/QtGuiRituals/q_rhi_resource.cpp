//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qset.h>
#include <iterator>
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <cstring>

//  A QRhiResource that Python can take functions over in. Every QRhiResource
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQRhiResourceCall0)(const void *, int *);
typedef void (*CuteQRhiResourceCall1)(const void *, int *);
class CuteQRhiResource : public QRhiResource {
public:
  using QRhiResource::QRhiResource;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK12QRhiResource12resourceTypeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN12QRhiResource7destroyEv")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  Type QRhiResource::resourceType() const
  QRhiResource::Type resourceType() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQRhiResourceCall0 call = reinterpret_cast<CuteQRhiResourceCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return static_cast<QRhiResource::Type>(given);
    }
    return {};
  }

  //  void QRhiResource::destroy()
  void destroy() override {
    if (taken[1]) {
      int handled = 0;
      CuteQRhiResourceCall1 call = reinterpret_cast<CuteQRhiResourceCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
  }
};

//  QRhiResource::~QRhiResource()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QRhiResourceD1Ev(QRhiResource *self) {
  delete self;
}

//  Type QRhiResource::resourceType() const
extern "C" Q_DECL_EXPORT
QRhiResource::Type ritual_ZNK12QRhiResource12resourceTypeEv(
    const QRhiResource *self) {
  return self->resourceType();
}

//  void QRhiResource::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QRhiResource7destroyEv(QRhiResource *self) {
  self->destroy();
}

//  void QRhiResource::deleteLater()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QRhiResource11deleteLaterEv(QRhiResource *self) {
  self->deleteLater();
}

//  QByteArray QRhiResource::name() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK12QRhiResource4nameEv(const QRhiResource *self) {
  return new QByteArray(self->name());
}

//  void QRhiResource::setName(const QByteArray &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QRhiResource7setNameERK10QByteArray(
    QRhiResource *self,
    const QByteArray *name) {
  self->setName(*name);
}

//  quint64 QRhiResource::globalResourceId() const
extern "C" Q_DECL_EXPORT
quint64 ritual_ZNK12QRhiResource16globalResourceIdEv(
    const QRhiResource *self) {
  return self->globalResourceId();
}

//  QRhi *QRhiResource::rhi() const
extern "C" Q_DECL_EXPORT
QRhi *ritual_ZNK12QRhiResource3rhiEv(const QRhiResource *self) {
  return self->rhi();
}

//  QRhiResource::QRhiResource(QRhiImplementation *rhi)
extern "C" Q_DECL_EXPORT
QRhiResource *ritual_ZN12QRhiResourceC1EP18QRhiImplementation(
    QRhiImplementation *rhi) {
  return new CuteQRhiResource(rhi);
}

//  a Python function taken by a CuteQRhiResource, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRhiResource(
    QRhiResource *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRhiResource *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QRhiImplementation * QRhiResource::m_rhi
extern "C" Q_DECL_EXPORT
QRhiImplementation *ritual_get_12QRhiResource5m_rhi(QRhiResource *self) {
  return self->m_rhi;
}

//  writes the data member QRhiImplementation * QRhiResource::m_rhi
extern "C" Q_DECL_EXPORT
void ritual_set_12QRhiResource5m_rhi(
    QRhiResource *self,
    QRhiImplementation *value) {
  self->m_rhi = value;
}

//  reads the data member quint64 QRhiResource::m_id
extern "C" Q_DECL_EXPORT
quint64 ritual_get_12QRhiResource4m_id(QRhiResource *self) {
  return self->m_id;
}

//  writes the data member quint64 QRhiResource::m_id
extern "C" Q_DECL_EXPORT
void ritual_set_12QRhiResource4m_id(QRhiResource *self, quint64 value) {
  self->m_id = value;
}

//  reads the data member QByteArray QRhiResource::m_objectName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_12QRhiResource12m_objectName(QRhiResource *self) {
  return &self->m_objectName;
}

//  writes the data member QByteArray QRhiResource::m_objectName
extern "C" Q_DECL_EXPORT
void ritual_set_12QRhiResource12m_objectName(
    QRhiResource *self,
    const QByteArray *value) {
  self->m_objectName = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSet<QRhiResource *>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QRhiResource *> *ritual_qset_make_QRhiResource_ptr() {
  return new QSet<QRhiResource *>();
}

//  void QSet<QRhiResource *>::insert(const QRhiResource * &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QRhiResource_ptr(
    QSet<QRhiResource *> *self,
    QRhiResource *element) {
  self->insert(element);
}

//  qsizetype QSet<QRhiResource *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QRhiResource_ptr(
    const QSet<QRhiResource *> *self) {
  return self->size();
}

//  const QRhiResource * &QSet<QRhiResource *>::const_iterator::operator*()
//      const
extern "C" Q_DECL_EXPORT
QRhiResource *ritual_qset_at_QRhiResource_ptr(
    const QSet<QRhiResource *> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<QRhiResource *>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QRhiResource_ptr(QSet<QRhiResource *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>

//  QList<QRhiResource *>::QList()
extern "C" Q_DECL_EXPORT
QList<QRhiResource *> *ritual_list_make_QRhiResource_ptr() {
  return new QList<QRhiResource *>();
}

//  void QList<QRhiResource *>::append(const QRhiResource * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QRhiResource_ptr(
    QList<QRhiResource *> *self,
    QRhiResource *element) {
  self->append(element);
}

//  qsizetype QList<QRhiResource *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QRhiResource_ptr(
    const QList<QRhiResource *> *self) {
  return self->size();
}

//  const QRhiResource * &QList<QRhiResource *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QRhiResource *ritual_list_at_QRhiResource_ptr(
    const QList<QRhiResource *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QRhiResource *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QRhiResource_ptr(QList<QRhiResource *> *self) {
  delete self;
}

//  QHash<QRhiResource *, bool>: QHash<QRhiResource *, bool>()
extern "C" Q_DECL_EXPORT
QHash<QRhiResource *, bool> *ritual_map_make_QHash_QRhiResource_ptr_bool() {
  return new QHash<QRhiResource *, bool>();
}

//  QHash<QRhiResource *, bool>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QRhiResource_ptr_bool(
    QHash<QRhiResource *, bool> *self,
    QRhiResource *key,
    bool value) {
  self->insert(key, value);
}

//  QHash<QRhiResource *, bool>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QRhiResource_ptr_bool(
    const QHash<QRhiResource *, bool> *self) {
  return self->size();
}

//  QHash<QRhiResource *, bool>: the key at a place
extern "C" Q_DECL_EXPORT
QRhiResource *ritual_map_key_QHash_QRhiResource_ptr_bool(
    const QHash<QRhiResource *, bool> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QRhiResource *, bool>: the value at a place
extern "C" Q_DECL_EXPORT
bool ritual_map_value_QHash_QRhiResource_ptr_bool(
    const QHash<QRhiResource *, bool> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QRhiResource *, bool>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QRhiResource_ptr_bool(
    const QHash<QRhiResource *, bool> *self,
    QRhiResource *key) {
  return self->contains(key);
}

//  QHash<QRhiResource *, bool>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_get_QHash_QRhiResource_ptr_bool(
    const QHash<QRhiResource *, bool> *self,
    QRhiResource *key) {
  return self->value(key);
}

//  QHash<QRhiResource *, bool>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QRhiResource_ptr_bool(
    QHash<QRhiResource *, bool> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiResource, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiResource() {
  return new QMetaType(QMetaType::fromType<QRhiResource>());
}

//  the QMetaType of QSet<QRhiResource *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QRhiResource_ptr() {
  return new QMetaType(QMetaType::fromType<QSet<QRhiResource *>>());
}

//  the QMetaSequence of QSet<QRhiResource *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QRhiResource_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QRhiResource *>>());
}

//  the QMetaType of QList<QRhiResource *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QRhiResource_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QRhiResource *>>());
}

//  the QMetaSequence of QList<QRhiResource *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QRhiResource_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QRhiResource *>>());
}

//  the QMetaType of QHash<QRhiResource *, bool>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QRhiResource_ptr_bool() {
  return new QMetaType(QMetaType::fromType<QHash<QRhiResource *, bool>>());
}

//  the QMetaAssociation of QHash<QRhiResource *, bool>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QRhiResource_ptr_bool() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QRhiResource *, bool>>());
}
