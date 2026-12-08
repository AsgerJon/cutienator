//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/qgrpcinterceptorchain.h, Qt 6.12.0. Edited by hand on 2026-11-25:
//  added by hand, rituals for functions the generator leaves out: 2. Kept as
//  it is when the generator runs again. Changes made here are lost, save
//  ritual_cute_chain_add_interceptor and ritual_cute_chain_add_none, with
//  the template CuteInterceptorOf, written by hand on 2026-12-08 and kept
//  by hand; see bin/dev_tooling/by_hand.txt.
#include <QtGrpc/qgrpcinterceptorchain.h>
#include <QtCore/QSpan>
#include <QtCore/qvarlengtharray.h>

//  QGrpcInterceptorChain::QGrpcInterceptorChain()
extern "C" Q_DECL_EXPORT
QGrpcInterceptorChain *ritual_ZN21QGrpcInterceptorChainC1Ev() {
  return new QGrpcInterceptorChain();
}

//  QGrpcInterceptorChain::~QGrpcInterceptorChain()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGrpcInterceptorChainD1Ev(QGrpcInterceptorChain *self) {
  delete self;
}

//  QGrpcInterceptorChain::QGrpcInterceptorChain(QGrpcInterceptorChain
//      &&other)
extern "C" Q_DECL_EXPORT
QGrpcInterceptorChain *ritual_ZN21QGrpcInterceptorChainC1EOS_(
    QGrpcInterceptorChain *other) {
  return new QGrpcInterceptorChain(std::move(*other));
}

//  QGrpcInterceptorChain
//      &QGrpcInterceptorChain::operator=(QGrpcInterceptorChain &&other)
extern "C" Q_DECL_EXPORT
QGrpcInterceptorChain *ritual_ZN21QGrpcInterceptorChainaSEOS_(
    QGrpcInterceptorChain *self,
    QGrpcInterceptorChain *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QGrpcInterceptorChain::swap(QGrpcInterceptorChain &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGrpcInterceptorChain4swapERS_(
    QGrpcInterceptorChain *self,
    QGrpcInterceptorChain *other) {
  self->swap(*other);
}

//  void QGrpcInterceptorChain::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGrpcInterceptorChain5clearEv(QGrpcInterceptorChain *self) {
  self->clear();
}

//  qsizetype QGrpcInterceptorChain::size() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK21QGrpcInterceptorChain4sizeEv(
    const QGrpcInterceptorChain *self) {
  return self->size();
}

//  bool QGrpcInterceptorChain::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QGrpcInterceptorChain7isEmptyEv(
    const QGrpcInterceptorChain *self) {
  return self->isEmpty();
}

//  bool QGrpcInterceptorChain::empty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QGrpcInterceptorChain5emptyEv(
    const QGrpcInterceptorChain *self) {
  return self->empty();
}

//  bool QGrpcInterceptorChain::hasHandlerFor(QtGrpc::InterceptorCapability
//      cap) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QGrpcInterceptorChain13hasHandlerForEN6QtGrpc21InterceptorCapabilityE(
    const QGrpcInterceptorChain *self,
    QtGrpc::InterceptorCapability cap) {
  return self->hasHandlerFor(cap);
}





//  QtGrpc::InterceptorCapabilities QGrpcInterceptorChain::capabilities()
//      const
extern "C" Q_DECL_EXPORT
unsigned long long ritual_ZNK21QGrpcInterceptorChain12capabilitiesEv(
    const QGrpcInterceptorChain *self) {
  return static_cast<unsigned long long>(self->capabilities().toInt());
}

//  QtGrpc::InterceptorCapabilities
//      QGrpcInterceptorChain::capabilitiesAt(qsizetype index) const
extern "C" Q_DECL_EXPORT
unsigned long long ritual_ZNK21QGrpcInterceptorChain14capabilitiesAtEx(
    const QGrpcInterceptorChain *self,
    qsizetype index) {
  return static_cast<unsigned long long>(
      self->capabilitiesAt(index).toInt());
}

//  Written by hand on 2026-12-08, for QGrpcInterceptorChain.add and
//  QGrpcInterceptorChain.set with interceptors of Python: Qt's public
//  template 'bool QGrpcInterceptorChain::add<T>(std::unique_ptr<T>
//  &&interceptor)'. Qt reads the capabilities of an interceptor off the
//  interceptor classes T is built on while C++ compiles, so T must be
//  built on just those the class of the Python interceptor is built on.
//  'CuteInterceptorOf<Mask>' is built on the interceptor classes whose
//  bits 'Mask' has, in the order of QtGrpc::InterceptorCapability, and on
//  an empty stand-in for each other one; each of its functions calls the
//  function of C Python gives, with the key of the interceptor, the place
//  of the class among the eight, and the address of each thing Qt hands
//  it. What the function of C gives is read for 'onStart' alone, as its
//  Continuation. 'ritual_cute_chain_add_interceptor' picks, by the mask,
//  the one of 256 instances of the template that makes such an object and
//  hands Qt its 'std::unique_ptr': Qt owns it, and removes it when the
//  chain, or the channel that took it, lets go; its destructor then calls
//  'drop' with the key, so Python lets go of its interceptor exactly then.
//  'ritual_cute_chain_add_none' is Qt's template with no object, which
//  warns and gives false, as a None handed to Qt's 'add' in C++.
#include <QtGrpc/qgrpcinterceptor.h>
#include <array>
#include <cstddef>
#include <memory>
#include <type_traits>
#include <utility>

namespace {

typedef int (*CuteInterceptorCall)(
    void *key, int place, void *first, void *second, void *third);
typedef void (*CuteInterceptorDrop)(void *key);

struct CuteInterceptorLink {
  CuteInterceptorCall call;
  CuteInterceptorDrop drop;
  void *key;
};

template <int Place>
struct CuteNoInterceptor {};

template <int Place>
struct CuteOn;

template <>
struct CuteOn<0> : QGrpcStartInterceptor {
  const CuteInterceptorLink *link = nullptr;
  Continuation onStart(
      QGrpcInterceptionContext &context, QProtobufMessage &message,
      QGrpcCallOptions &callOptions) override {
    return static_cast<Continuation>(
        link->call(link->key, 0, &context, &message, &callOptions));
  }
};

template <>
struct CuteOn<1> : QGrpcInitialMetadataInterceptor {
  const CuteInterceptorLink *link = nullptr;
  void onInitialMetadata(
      QGrpcInterceptionContext &context,
      QMultiHash<QByteArray, QByteArray> &metadata) override {
    link->call(link->key, 1, &context, &metadata, nullptr);
  }
};

template <>
struct CuteOn<2> : QGrpcMessageReceivedInterceptor {
  const CuteInterceptorLink *link = nullptr;
  void onMessageReceived(
      QGrpcInterceptionContext &context, QByteArray &messageData) override {
    link->call(link->key, 2, &context, &messageData, nullptr);
  }
};

template <>
struct CuteOn<3> : QGrpcWriteMessageInterceptor {
  const CuteInterceptorLink *link = nullptr;
  void onWriteMessage(
      QGrpcInterceptionContext &context, QProtobufMessage &message) override {
    link->call(link->key, 3, &context, &message, nullptr);
  }
};

template <>
struct CuteOn<4> : QGrpcWritesDoneInterceptor {
  const CuteInterceptorLink *link = nullptr;
  void onWritesDone(QGrpcInterceptionContext &context) override {
    link->call(link->key, 4, &context, nullptr, nullptr);
  }
};

template <>
struct CuteOn<5> : QGrpcTrailingMetadataInterceptor {
  const CuteInterceptorLink *link = nullptr;
  void onTrailingMetadata(
      QGrpcInterceptionContext &context,
      QMultiHash<QByteArray, QByteArray> &metadata) override {
    link->call(link->key, 5, &context, &metadata, nullptr);
  }
};

template <>
struct CuteOn<6> : QGrpcFinishedInterceptor {
  const CuteInterceptorLink *link = nullptr;
  void onFinished(
      QGrpcInterceptionContext &context, QGrpcStatus &status) override {
    link->call(link->key, 6, &context, &status, nullptr);
  }
};

template <>
struct CuteOn<7> : QGrpcCancelInterceptor {
  const CuteInterceptorLink *link = nullptr;
  void onCancel(QGrpcInterceptionContext &context) override {
    link->call(link->key, 7, &context, nullptr, nullptr);
  }
};

template <unsigned Mask, int Place>
using CutePart = std::conditional_t<
    ((Mask >> Place) & 1u) != 0, CuteOn<Place>, CuteNoInterceptor<Place>>;

template <unsigned Mask>
class CuteInterceptorOf final
    : public CutePart<Mask, 0>, public CutePart<Mask, 1>,
      public CutePart<Mask, 2>, public CutePart<Mask, 3>,
      public CutePart<Mask, 4>, public CutePart<Mask, 5>,
      public CutePart<Mask, 6>, public CutePart<Mask, 7> {
public:
  CuteInterceptorOf(
      CuteInterceptorCall call, CuteInterceptorDrop drop, void *key)
      : cuteLink{call, drop, key} {
    linkParts(std::make_index_sequence<8>{});
  }

  ~CuteInterceptorOf() { cuteLink.drop(cuteLink.key); }

private:
  CuteInterceptorLink cuteLink;

  template <std::size_t... Places>
  void linkParts(std::index_sequence<Places...>) {
    (linkPart<Places>(), ...);
  }

  template <std::size_t Place>
  void linkPart() {
    if constexpr (((Mask >> Place) & 1u) != 0)
      static_cast<CuteOn<static_cast<int>(Place)> &>(*this).link =
          &cuteLink;
  }
};

typedef bool (*CuteChainAdd)(
    QGrpcInterceptorChain *, CuteInterceptorCall, CuteInterceptorDrop,
    void *);

template <unsigned Mask>
bool cuteChainAdd(
    QGrpcInterceptorChain *chain, CuteInterceptorCall call,
    CuteInterceptorDrop drop, void *key) {
  if constexpr (Mask == 0) {
    drop(key);
    return false;
  } else {
    return chain->add(
        std::make_unique<CuteInterceptorOf<Mask>>(call, drop, key));
  }
}

template <std::size_t... Masks>
constexpr std::array<CuteChainAdd, sizeof...(Masks)> cuteChainAdders(
    std::index_sequence<Masks...>) {
  return {{&cuteChainAdd<static_cast<unsigned>(Masks)>...}};
}

}  // namespace

extern "C" Q_DECL_EXPORT
bool ritual_cute_chain_add_interceptor(
    QGrpcInterceptorChain *self,
    unsigned mask,
    void *call,
    void *drop,
    void *key) {
  static constexpr auto adders = cuteChainAdders(
      std::make_index_sequence<256>{});
  CuteInterceptorDrop dropping = reinterpret_cast<CuteInterceptorDrop>(drop);
  if (mask >= adders.size()) {
    dropping(key);
    return false;
  }
  return adders[mask](
      self, reinterpret_cast<CuteInterceptorCall>(call), dropping, key);
}

extern "C" Q_DECL_EXPORT
bool ritual_cute_chain_add_none(QGrpcInterceptorChain *self) {
  return self->add(std::unique_ptr<CuteInterceptorOf<1>>());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.



//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGrpcInterceptorChain, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGrpcInterceptorChain() {
  return new QMetaType(QMetaType::fromType<QGrpcInterceptorChain>());
}
