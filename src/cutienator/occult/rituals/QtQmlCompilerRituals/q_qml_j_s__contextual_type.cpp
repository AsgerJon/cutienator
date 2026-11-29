//  Written by hand on 2026-11-25 from
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljscontextualtypes_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  Qt does not export this class: only its inline functions are
//  written, the default constructor and the destructor.
//  Not written: the two constructors taking 'ImportedScope<...>' or
//  'QQmlJSScope::ConstPtr', which are templates ('QQmlJS::ImportedScope'
//  is the base of this class, and the generator wrote its name without
//  the namespace 'QQmlJS').
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljscontextualtypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJS::ContextualType::ContextualType()
extern "C" Q_DECL_EXPORT
QQmlJS::ContextualType *ritual_ZN6QQmlJS14ContextualTypeC1Ev() {
  return new QQmlJS::ContextualType();
}

//  QQmlJS::ContextualType::~ContextualType()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS14ContextualTypeD1Ev(QQmlJS::ContextualType *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlJS::ContextualType::ContextualType(const QQmlJS::ContextualType
//      &other)
extern "C" Q_DECL_EXPORT
QQmlJS::ContextualType *ritual_ZN6QQmlJS14ContextualTypeC1ERKS0_(
    const QQmlJS::ContextualType *other) {
  return new QQmlJS::ContextualType(*other);
}

//  reads the data member quint8 QQmlJS::ContextualType::m_precedence
extern "C" Q_DECL_EXPORT
quint8 ritual_get_6QQmlJS14ContextualType12m_precedence(
    QQmlJS::ContextualType *self) {
  return self->m_precedence;
}

//  writes the data member quint8 QQmlJS::ContextualType::m_precedence
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS14ContextualType12m_precedence(
    QQmlJS::ContextualType *self,
    quint8 value) {
  self->m_precedence = value;
}
