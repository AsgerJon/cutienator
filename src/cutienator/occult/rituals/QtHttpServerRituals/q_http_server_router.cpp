//  Written by dev_tooling.RitualGenerator from the records of
//  QtHttpServer/qhttpserverrouter.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-06: ritual_cute_http_router_add_rule, for
//  QHttpServerRouter.addRuleHelper and QHttpServerRouter.addRuleImpl.
//  Changed by hand on 2026-12-12 and kept by hand, see
//  bin/dev_tooling/by_hand.txt:
//  ritual_ZNKR17QHttpServerRouter10convertersEv, each giving a copy of the
//  map.
#include <QtHttpServer/qhttpserverrouter.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qanystringview.h>
#include <QtCore/qstring.h>
#include <QtHttpServer/qhttpserverrequest.h>
#include <array>
#include <cstddef>
#include <memory>
#include <utility>



//  QHttpServerRouter::QHttpServerRouter(QAbstractHttpServer *server)
extern "C" Q_DECL_EXPORT
QHttpServerRouter *ritual_ZN17QHttpServerRouterC1EP19QAbstractHttpServer(
    QAbstractHttpServer *server) {
  return new QHttpServerRouter(server);
}

//  QHttpServerRouter::~QHttpServerRouter()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpServerRouterD1Ev(QHttpServerRouter *self) {
  delete self;
}

//  void QHttpServerRouter::addConverter(QMetaType metaType, QAnyStringView
//      regexp)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpServerRouter12addConverterE9QMetaType14QAnyStringView(
    QHttpServerRouter *self,
    const QMetaType *metaType,
    const QString *regexp) {
  self->addConverter(*metaType, QAnyStringView(*regexp));
}

//  void QHttpServerRouter::removeConverter(QMetaType metaType)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpServerRouter15removeConverterE9QMetaType(
    QHttpServerRouter *self,
    const QMetaType *metaType) {
  self->removeConverter(*metaType);
}

//  void QHttpServerRouter::clearConverters()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHttpServerRouter15clearConvertersEv(
    QHttpServerRouter *self) {
  self->clearConverters();
}

//  const QHash<QMetaType, QString> &QHttpServerRouter::converters() const
//  By hand on 2026-12-12: a copy for Python, as the cute function takes
//  what it is given as its own. The address of Qt's own map was given
//  before, and Python freed it.
extern "C" Q_DECL_EXPORT
const QHash<QMetaType, QString> *ritual_ZNKR17QHttpServerRouter10convertersEv(
    const QHttpServerRouter *self) {
  return new QHash<QMetaType, QString>(self->converters());
}

//  bool QHttpServerRouter::handleRequest(const QHttpServerRequest &request,
//      QHttpServerResponder &responder) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QHttpServerRouter13handleRequestERK18QHttpServerRequestR20QHttpServerResponder(
    const QHttpServerRouter *self,
    const QHttpServerRequest *request,
    QHttpServerResponder *responder) {
  return self->handleRequest(*request, *responder);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtHttpServer/qhttpserverrouterrule.h>


//  QHttpServerRouter::addRuleHelper<ViewTraits, Idx...>(rule,
//  std::index_sequence<Idx...>), written by hand on 2026-12-06, for
//  QHttpServerRouter.addRuleHelper, and for QHttpServerRouter.addRuleImpl,
//  whose list in braces is the same list. Qt's template is one line: Qt's
//  own 'addRuleImpl' with the list of the QMetaType of each parameter of a
//  handler. This runs that line with the types Python hands over: 'types'
//  the addresses of 'count' QMetaType objects, each of which Qt copies. Qt
//  owns the rule from here on, as the std::unique_ptr it takes, and removes
//  one it refuses, giving no rule back.
//
//  Qt takes the types as a std::initializer_list, which C++ makes only of a
//  list written out in the code, of a length the compiler knows. So the
//  compiler writes the call out once for each length from 0 to
//  cuteMostTypes, and the ritual picks the one of 'count'. Python refuses a
//  longer list before the call (QHttpServerRouter.addRuleHelper says the
//  same number); called with one all the same, nothing is done: the rule
//  stays the caller's, and no rule is given back.
namespace {

constexpr std::size_t cuteMostTypes = 64;

typedef QHttpServerRouterRule *(*CuteAddRule)(
    QHttpServerRouter *, QHttpServerRouterRule *, const QMetaType *const *);

//  Qt's 'addRuleImpl' with the list of the types at the places I, written
//  out.
template <std::size_t... I>
QHttpServerRouterRule *cuteAddRuleOf(
    QHttpServerRouter *self,
    QHttpServerRouterRule *rule,
    const QMetaType *const *types,
    std::index_sequence<I...>) {
  Q_UNUSED(types);
  return self->addRuleImpl(
      std::unique_ptr<QHttpServerRouterRule>(rule), {*types[I]...});
}

//  The same for the first N types.
template <std::size_t N>
QHttpServerRouterRule *cuteAddRule(
    QHttpServerRouter *self,
    QHttpServerRouterRule *rule,
    const QMetaType *const *types) {
  return cuteAddRuleOf(self, rule, types, std::make_index_sequence<N>{});
}

//  One such function for each length, at the place of its length.
template <std::size_t... N>
constexpr std::array<CuteAddRule, sizeof...(N)> cuteAddRules(
    std::index_sequence<N...>) {
  return {{&cuteAddRule<N>...}};
}

}  // namespace

extern "C" Q_DECL_EXPORT
QHttpServerRouterRule *ritual_cute_http_router_add_rule(
    QHttpServerRouter *self,
    QHttpServerRouterRule *rule,
    const QMetaType *const *types,
    qsizetype count) {
  static constexpr auto rules =
      cuteAddRules(std::make_index_sequence<cuteMostTypes + 1>{});
  if (count < 0 || static_cast<std::size_t>(count) > cuteMostTypes)
    return nullptr;
  return rules[static_cast<std::size_t>(count)](self, rule, types);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QHttpServerRouter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHttpServerRouter() {
  return new QMetaType(QMetaType::fromType<QHttpServerRouter>());
}
