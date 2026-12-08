//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-06: ritual_cute_rhi_set_resource_bindings.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdebug.h>
#include <cstring>
#include <QtCore/QVector>

//  A QRhiShaderResourceBindings that Python can take functions over in. Every QRhiShaderResourceBindings
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQRhiShaderResourceBindingsCall0)(const void *, int *);
typedef bool (*CuteQRhiShaderResourceBindingsCall1)(const void *, int *);
typedef void (*CuteQRhiShaderResourceBindingsCall2)(const void *, int, int *);
typedef void (*CuteQRhiShaderResourceBindingsCall3)(const void *, int *);
class CuteQRhiShaderResourceBindings : public QRhiShaderResourceBindings {
public:
  using QRhiShaderResourceBindings::QRhiShaderResourceBindings;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK12QRhiResource12resourceTypeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QRhiShaderResourceBindings6createEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QRhiShaderResourceBindings15updateResourcesE6QFlagsINS_10UpdateFlagEE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN12QRhiResource7destroyEv")) {
      taken[3] = call;
      return true;
    }
    return false;
  }

  //  QRhiResource::Type QRhiShaderResourceBindings::resourceType() const
  QRhiResource::Type resourceType() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQRhiShaderResourceBindingsCall0 call = reinterpret_cast<CuteQRhiShaderResourceBindingsCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return static_cast<QRhiResource::Type>(given);
    }
    return QRhiShaderResourceBindings::resourceType();
  }

  //  bool QRhiShaderResourceBindings::create()
  bool create() override {
    if (taken[1]) {
      int handled = 0;
      CuteQRhiShaderResourceBindingsCall1 call = reinterpret_cast<CuteQRhiShaderResourceBindingsCall1>(taken[1]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return {};
  }

  //  void QRhiShaderResourceBindings::updateResources(UpdateFlags flags)
  void updateResources(
      QRhiShaderResourceBindings::UpdateFlags flags) override {
    if (taken[2]) {
      int handled = 0;
      CuteQRhiShaderResourceBindingsCall2 call = reinterpret_cast<CuteQRhiShaderResourceBindingsCall2>(taken[2]);
      call(this, static_cast<int>(flags.toInt()), &handled);
      if (handled) return;
    }
  }

  //  void QRhiResource::destroy()
  void destroy() override {
    if (taken[3]) {
      int handled = 0;
      CuteQRhiShaderResourceBindingsCall3 call = reinterpret_cast<CuteQRhiShaderResourceBindingsCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
  }
};

//  QRhiResource::Type QRhiShaderResourceBindings::resourceType() const
extern "C" Q_DECL_EXPORT
QRhiResource::Type ritual_ZNK26QRhiShaderResourceBindings12resourceTypeEv(
    const QRhiShaderResourceBindings *self) {
  return self->resourceType();
}

//  void QRhiShaderResourceBindings::setBindings(std::initializer_list<QRhiSh
//      aderResourceBinding> list)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRhiShaderResourceBindings11setBindingsESt16initializer_listI25QRhiShaderResourceBindingE(
    QRhiShaderResourceBindings *self,
    const std::initializer_list<QRhiShaderResourceBinding> *list) {
  self->setBindings(*list);
}

//  const QRhiShaderResourceBinding
//      *QRhiShaderResourceBindings::cbeginBindings() const
extern "C" Q_DECL_EXPORT
const QRhiShaderResourceBinding *ritual_ZNK26QRhiShaderResourceBindings14cbeginBindingsEv(
    const QRhiShaderResourceBindings *self) {
  return self->cbeginBindings();
}

//  const QRhiShaderResourceBinding
//      *QRhiShaderResourceBindings::cendBindings() const
extern "C" Q_DECL_EXPORT
const QRhiShaderResourceBinding *ritual_ZNK26QRhiShaderResourceBindings12cendBindingsEv(
    const QRhiShaderResourceBindings *self) {
  return self->cendBindings();
}

//  const QRhiShaderResourceBinding
//      *QRhiShaderResourceBindings::bindingAt(qsizetype index) const
extern "C" Q_DECL_EXPORT
const QRhiShaderResourceBinding *ritual_ZNK26QRhiShaderResourceBindings9bindingAtEx(
    const QRhiShaderResourceBindings *self,
    qsizetype index) {
  return self->bindingAt(index);
}

//  qsizetype QRhiShaderResourceBindings::bindingCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK26QRhiShaderResourceBindings12bindingCountEv(
    const QRhiShaderResourceBindings *self) {
  return self->bindingCount();
}

//  bool QRhiShaderResourceBindings::isLayoutCompatible(const
//      QRhiShaderResourceBindings *other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QRhiShaderResourceBindings18isLayoutCompatibleEPKS_(
    const QRhiShaderResourceBindings *self,
    const QRhiShaderResourceBindings *other) {
  return self->isLayoutCompatible(other);
}

//  QVector<quint32>
//      QRhiShaderResourceBindings::serializedLayoutDescription() const
extern "C" Q_DECL_EXPORT
QVector<quint32> *ritual_ZNK26QRhiShaderResourceBindings27serializedLayoutDescriptionEv(
    const QRhiShaderResourceBindings *self) {
  return new QVector<quint32>(self->serializedLayoutDescription());
}

//  bool QRhiShaderResourceBindings::create()
extern "C" Q_DECL_EXPORT
bool ritual_ZN26QRhiShaderResourceBindings6createEv(
    QRhiShaderResourceBindings *self) {
  return self->create();
}

//  void QRhiShaderResourceBindings::updateResources(UpdateFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRhiShaderResourceBindings15updateResourcesE6QFlagsINS_10UpdateFlagEE(
    QRhiShaderResourceBindings *self,
    int flags) {
  self->updateResources(
      QFlags<QRhiShaderResourceBindings::UpdateFlag>::fromInt(flags));
}

//  QRhiShaderResourceBindings::QRhiShaderResourceBindings(QRhiImplementation
//      *rhi)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_ZN26QRhiShaderResourceBindingsC1EP18QRhiImplementation(
    QRhiImplementation *rhi) {
  return new CuteQRhiShaderResourceBindings(rhi);
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug a0, const QRhiShaderResourceBindings &a1)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK26QRhiShaderResourceBindings(
    const QDebug *a0,
    const QRhiShaderResourceBindings *a1) {
  return new QDebug(operator<<(*a0, *a1));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

//  a Python function taken by a CuteQRhiShaderResourceBindings, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRhiShaderResourceBindings(
    QRhiShaderResourceBindings *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRhiShaderResourceBindings *>(self)->take(key, call);
}

//  QRhiResource::Type QRhiShaderResourceBindings::resourceType() const
extern "C" Q_DECL_EXPORT
QRhiResource::Type ritual_own_ZNK26QRhiShaderResourceBindings12resourceTypeEv(
    const QRhiShaderResourceBindings *self) {
  return self->QRhiShaderResourceBindings::resourceType();
}

//  a QVector<quint32> a ritual of QRhiShaderResourceBindings gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QRhiShaderResourceBindings__QVector_quint32(
    QVector<quint32> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member size_t QRhiShaderResourceBindings::m_layoutDescHash
extern "C" Q_DECL_EXPORT
size_t ritual_get_26QRhiShaderResourceBindings16m_layoutDescHash(
    QRhiShaderResourceBindings *self) {
  return self->m_layoutDescHash;
}

//  writes the data member size_t
//      QRhiShaderResourceBindings::m_layoutDescHash
extern "C" Q_DECL_EXPORT
void ritual_set_26QRhiShaderResourceBindings16m_layoutDescHash(
    QRhiShaderResourceBindings *self,
    size_t value) {
  self->m_layoutDescHash = value;
}

//  reads the data member QVector<quint32>
//      QRhiShaderResourceBindings::m_layoutDesc
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_26QRhiShaderResourceBindings12m_layoutDesc(
    QRhiShaderResourceBindings *self) {
  return &self->m_layoutDesc;
}

//  writes the data member QVector<quint32>
//      QRhiShaderResourceBindings::m_layoutDesc
extern "C" Q_DECL_EXPORT
void ritual_set_26QRhiShaderResourceBindings12m_layoutDesc(
    QRhiShaderResourceBindings *self,
    const QList<unsigned int> *value) {
  self->m_layoutDesc = *value;
}

//  QRhiShaderResourceBindings::setBindings<InputIterator>(first, last),
//  written by hand on 2026-12-06. Python hands the addresses of the objects
//  of one iterable and their count; Qt's template runs over copies made
//  here and copies each into Qt's own container, so Python keeps its own.
//  The copies are made first: Qt's template empties its container before
//  it reads, and an object handed over may live in that very container,
//  as one that 'bindingAt' gave.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_set_resource_bindings(
    QRhiShaderResourceBindings *self,
    const QRhiShaderResourceBinding *const *items,
    qsizetype count) {
  QVarLengthArray<QRhiShaderResourceBinding, 8> copies;
  for (qsizetype i = 0; i < count; ++i)
    copies.append(*items[i]);
  self->setBindings(copies.cbegin(), copies.cend());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiShaderResourceBindings, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiShaderResourceBindings() {
  return new QMetaType(QMetaType::fromType<QRhiShaderResourceBindings>());
}
