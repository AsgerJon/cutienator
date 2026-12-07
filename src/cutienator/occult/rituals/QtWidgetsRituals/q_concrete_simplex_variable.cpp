//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qsimplex_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qsimplex_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QConcreteSimplexVariable::~QConcreteSimplexVariable()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QConcreteSimplexVariableD1Ev(
    QConcreteSimplexVariable *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  QConcreteSimplexVariable::QConcreteSimplexVariable()
extern "C" Q_DECL_EXPORT
QConcreteSimplexVariable *ritual_ZN24QConcreteSimplexVariableC1Ev() {
  return new QConcreteSimplexVariable();
}

//  QConcreteSimplexVariable::QConcreteSimplexVariable(const
//      QConcreteSimplexVariable &other)
extern "C" Q_DECL_EXPORT
QConcreteSimplexVariable *ritual_ZN24QConcreteSimplexVariableC1ERKS_(
    const QConcreteSimplexVariable *other) {
  return new QConcreteSimplexVariable(*other);
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  the QMetaType of QConcreteSimplexVariable, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QConcreteSimplexVariable() {
  return new QMetaType(QMetaType::fromType<QConcreteSimplexVariable>());
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
