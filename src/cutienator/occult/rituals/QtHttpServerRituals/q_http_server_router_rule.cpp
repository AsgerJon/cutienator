//  Written by dev_tooling.RitualGenerator from the records of
//  QtHttpServer/qhttpserverrouterrule.h, Qt 6.12.0. Changes made here are
//  lost, save ritual_cute_http_rule_new, written by hand on 2026-12-08 and
//  kept by hand; see bin/dev_tooling/by_hand.txt.
//  Edited by hand on 2026-12-06: ritual_cute_http_rule_create_path_regexp,
//  for QHttpServerRouterRule.createPathRegexp.
#include <QtHttpServer/qhttpserverrouterrule.h>
#include <QtCore/qstring.h>
#include <QtHttpServer/qhttpserverrequest.h>
#include <cstring>
#include <QtCore/QMetaType>
#include <QtCore/qhash.h>
#include <array>
#include <cstddef>
#include <utility>

//  Only a class built on QHttpServerRouterRule may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQHttpServerRouterRule : QHttpServerRouterRule {
  using QHttpServerRouterRule::matches;
};

//  A QHttpServerRouterRule that Python can take functions over in. Every QHttpServerRouterRule
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQHttpServerRouterRuleCall0)(const void *, const QHttpServerRequest *, QRegularExpressionMatch *, int *);
class CuteQHttpServerRouterRule : public QHttpServerRouterRule {
public:
  using QHttpServerRouterRule::QHttpServerRouterRule;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK21QHttpServerRouterRule7matchesERK18QHttpServerRequestP23QRegularExpressionMatch")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  bool QHttpServerRouterRule::matches(const QHttpServerRequest
  //      &request, QRegularExpressionMatch *match) const
  bool matches(
      const QHttpServerRequest &request,
      QRegularExpressionMatch *match) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQHttpServerRouterRuleCall0 call = reinterpret_cast<CuteQHttpServerRouterRuleCall0>(taken[0]);
      bool given = call(this, &request, match, &handled);
      if (handled) return given;
    }
    return QHttpServerRouterRule::matches(request, match);
  }
};




//  const QObject *QHttpServerRouterRule::contextObject() const
extern "C" Q_DECL_EXPORT
const QObject *ritual_ZNK21QHttpServerRouterRule13contextObjectEv(
    const QHttpServerRouterRule *self) {
  return self->contextObject();
}

//  QHttpServerRouterRule::~QHttpServerRouterRule()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QHttpServerRouterRuleD1Ev(QHttpServerRouterRule *self) {
  delete self;
}

//  bool QHttpServerRouterRule::exec(const QHttpServerRequest &request,
//      QHttpServerResponder &responder) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QHttpServerRouterRule4execERK18QHttpServerRequestR20QHttpServerResponder(
    const QHttpServerRouterRule *self,
    const QHttpServerRequest *request,
    QHttpServerResponder *responder) {
  return self->exec(*request, *responder);
}

//  bool QHttpServerRouterRule::hasValidMethods() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QHttpServerRouterRule15hasValidMethodsEv(
    const QHttpServerRouterRule *self) {
  return self->hasValidMethods();
}

//  bool
//      QHttpServerRouterRule::createPathRegexp(std::initializer_list<QMetaTy
//      pe> metaTypes, const QHash<QMetaType, QString> &converters)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QHttpServerRouterRule16createPathRegexpESt16initializer_listI9QMetaTypeERK5QHashIS1_7QStringE(
    QHttpServerRouterRule *self,
    const std::initializer_list<QMetaType> *metaTypes,
    const QHash<QMetaType, QString> *converters) {
  return self->createPathRegexp(*metaTypes, *converters);
}

//  bool QHttpServerRouterRule::matches(const QHttpServerRequest &request,
//      QRegularExpressionMatch *match) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QHttpServerRouterRule7matchesERK18QHttpServerRequestP23QRegularExpressionMatch(
    const QHttpServerRouterRule *self,
    const QHttpServerRequest *request,
    QRegularExpressionMatch *match) {
  return self->matches(*request, match);
}


//  a Python function taken by a CuteQHttpServerRouterRule, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QHttpServerRouterRule(
    QHttpServerRouterRule *self,
    const char *key,
    void *call) {
  return static_cast<CuteQHttpServerRouterRule *>(self)->take(key, call);
}

//  bool QHttpServerRouterRule::matches(const QHttpServerRequest &request,
//      QRegularExpressionMatch *match) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK21QHttpServerRouterRule7matchesERK18QHttpServerRequestP23QRegularExpressionMatch(
    const QHttpServerRouterRule *self,
    const QHttpServerRequest *request,
    QRegularExpressionMatch *match) {
  return static_cast<const OwnQHttpServerRouterRule *>(self)->OwnQHttpServerRouterRule::matches(
      *request,
      match);
}

//  QHttpServerRouterRule::createPathRegexp(std::initializer_list<QMetaType>
//  metaTypes, const QHash<QMetaType, QString> &converters), written by hand
//  on 2026-12-06, for QHttpServerRouterRule.createPathRegexp. Python hands
//  the addresses of 'count' QMetaType objects and the map of converters;
//  Qt's own function runs with them as they are and gives its answer.
//
//  Qt takes the types as a std::initializer_list, which C++ makes only of a
//  list written out in the code, of a length the compiler knows. So the
//  compiler writes the call out once for each length from 0 to
//  cuteMostPathTypes, and the ritual picks the one of 'count', as the
//  ritual of QHttpServerRouter.addRuleHelper does for Qt's 'addRuleImpl'.
//  Python refuses a longer list before the call
//  (QHttpServerRouterRule.createPathRegexp says the same number); called
//  with one all the same, nothing is done and false is given, as Qt gives
//  for a list it cannot use.
namespace {

constexpr std::size_t cuteMostPathTypes = 64;

typedef bool (*CutePathRegexp)(
    QHttpServerRouterRule *,
    const QMetaType *const *,
    const QHash<QMetaType, QString> *);

//  Qt's 'createPathRegexp' with the list of the types at the places I,
//  written out.
template <std::size_t... I>
bool cutePathRegexpOf(
    QHttpServerRouterRule *self,
    const QMetaType *const *types,
    const QHash<QMetaType, QString> *converters,
    std::index_sequence<I...>) {
  Q_UNUSED(types);
  return self->createPathRegexp({*types[I]...}, *converters);
}

//  The same for the first N types.
template <std::size_t N>
bool cutePathRegexp(
    QHttpServerRouterRule *self,
    const QMetaType *const *types,
    const QHash<QMetaType, QString> *converters) {
  return cutePathRegexpOf(
      self, types, converters, std::make_index_sequence<N>{});
}

//  One such function for each length, at the place of its length.
template <std::size_t... N>
constexpr std::array<CutePathRegexp, sizeof...(N)> cutePathRegexps(
    std::index_sequence<N...>) {
  return {{&cutePathRegexp<N>...}};
}

}  // namespace

extern "C" Q_DECL_EXPORT
bool ritual_cute_http_rule_create_path_regexp(
    QHttpServerRouterRule *self,
    const QMetaType *const *types,
    qsizetype count,
    const QHash<QMetaType, QString> *converters) {
  static constexpr auto regexps =
      cutePathRegexps(std::make_index_sequence<cuteMostPathTypes + 1>{});
  if (count < 0 || static_cast<std::size_t>(count) > cuteMostPathTypes)
    return false;
  return regexps[static_cast<std::size_t>(count)](self, types, converters);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHttpServerRouterRule, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHttpServerRouterRule() {
  return new QMetaType(QMetaType::fromType<QHttpServerRouterRule>());
}

//  Written by hand on 2026-12-08, for QHttpServerRouterRule(pathPattern,
//  methods, context, handler) with a handler of Python: Qt's public
//  template constructor, which the Cute++ class takes over with every
//  other, with a functor of C++ that calls 'call' with 'key' and what Qt
//  hands it, laid out as Qt lays out the arguments of a slot: 'args[0]'
//  no place of a return value, then the match, the request and the
//  responder. 'drop' is called with 'key' when the last copy of the
//  functor goes, with the rule, as the shared pointer counts the copies.
#include <QtCore/qregularexpression.h>
#include <QtHttpServer/qhttpserverresponder.h>
#include <memory>

extern "C" Q_DECL_EXPORT
QHttpServerRouterRule *ritual_cute_http_rule_new(
    const QString *pathPattern,
    int methods,
    const QObject *context,
    void (*call)(void *, void **),
    void (*drop)(void *),
    void *key) {
  std::shared_ptr<void> held(key, drop);
  return new CuteQHttpServerRouterRule(
      *pathPattern, QFlags<QHttpServerRequest::Method>::fromInt(methods),
      context,
      [call, held](const QRegularExpressionMatch &match,
                   const QHttpServerRequest &request,
                   QHttpServerResponder &responder) {
        void *args[] = {
            nullptr, const_cast<QRegularExpressionMatch *>(&match),
            const_cast<QHttpServerRequest *>(&request), &responder};
        call(held.get(), args);
      });
}
