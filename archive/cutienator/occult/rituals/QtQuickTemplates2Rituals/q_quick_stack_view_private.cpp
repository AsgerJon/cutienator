//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickstackview_p_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtGui/qtguiglobal.h>
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquickstackview_p.h>
#include <QtQuickTemplates2/private/qquickstackview_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquickstackelement_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4value_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qeventpoint.h>
#include <QtCore/qpoint.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickitemchangelistener_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtGui/qpalette.h>
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquickstackelement_p_p.h>
#include <QtQuickTemplates2/private/qquickstackview_p.h>
#include <QtQuickTemplates2/private/qquickstackview_p_p.h>
#include <QtQml/qqmlinfo.h>
#include <QtQml/qqmlengine.h>
#include <QtQml/qqmlcomponent.h>
#include <QtQml/qqmlincubator.h>
#include <QtQml/private/qv4qobjectwrapper_p.h>
#include <QtQml/private/qqmlcomponent_p.h>
#include <QtQml/private/qqmlengine_p.h>
#include <QtQml/private/qqmlincubator_p.h>
#include <QtQuickTemplates2/private/qquickstacktransition_p_p.h>
#include <QtQuickTemplates2/private/qquickstackelement_p_p.h>
#include <QtQuickTemplates2/private/qquickstackview_p_p.h>
#include <QtQuickTemplates2/private/qquickstackview_p_p.h>
#include <QtQuickTemplates2/private/qquickstackelement_p_p.h>
#if QT_CONFIG(quick_viewtransitions)
#include <QtQuickTemplates2/private/qquickstacktransition_p_p.h>
#endif
#include <QtCore/qscopedvaluerollback.h>
#include <QtQml/qqmlinfo.h>
#include <QtQml/qqmllist.h>
#include <QtQml/private/qv4qmlcontext_p.h>
#include <QtQml/private/qv4qobjectwrapper_p.h>
#include <QtQml/private/qv4variantobject_p.h>
#include <QtQml/private/qv4urlobject_p.h>
#include <QtQuick/private/qquickanimation_p.h>
#include <QtQuick/private/qquicktransition_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quicktemplates/qquickstackelement.cpp, line 21, as local:qquickstackelement.cpp:attachedStackObject
#if QT_CONFIG(quick_viewtransitions)
static QQuickStackViewAttached *attachedStackObject(QQuickStackElement *element)
{
    QQuickStackViewAttached *attached = qobject_cast<QQuickStackViewAttached *>(qmlAttachedPropertiesObject<QQuickStackView>(element->item, false));
    if (attached)
        QQuickStackViewAttachedPrivate::get(attached)->element = element;
    return attached;
}
#endif  // QT_CONFIG(quick_viewtransitions)

//  from ../qtdeclarative/src/quicktemplates/qquickstackelement.cpp, line 30, as local:qquickstackelement.cpp:QQuickStackIncubator
class QQuickStackIncubator : public QQmlIncubator
{
public:
    QQuickStackIncubator(QQuickStackElement *element)
        : QQmlIncubator(Synchronous),
          element(element)
    {
    }

protected:
    void setInitialState(QObject *object) override
    {
        auto privIncubator = QQmlIncubatorPrivate::get(this);
        if (QQmlEnginePrivate *enginePriv = privIncubator->enginePriv) {
            element->incubate(enginePriv->v4Engine.get(), object,
                              privIncubator->requiredProperties());
        }
    }

private:
    QQuickStackElement *element;
};

//  from ../qtdeclarative/src/quicktemplates/qquickstacktransition.cpp, line 11, as local:qquickstacktransition.cpp:exitTransition
static QQuickStackTransition exitTransition(QQuickStackView::Operation operation, QQuickStackElement *element, QQuickStackView *view)
{
    QQuickStackTransition st;
    st.status = QQuickStackView::Deactivating;
    st.element = element;

    const QQuickItemViewTransitioner *transitioner = QQuickStackViewPrivate::get(view)->transitioner;

    switch (operation) {
    case QQuickStackView::PushTransition:
        st.type = QQuickItemViewTransitioner::AddTransition;
        if (transitioner)
            st.transition = transitioner->addDisplacedTransition;
        break;
    case QQuickStackView::ReplaceTransition:
        st.type = QQuickItemViewTransitioner::MoveTransition;
        if (transitioner)
            st.transition = transitioner->moveDisplacedTransition;
        break;
    case QQuickStackView::PopTransition:
        st.target = true;
        st.type = QQuickItemViewTransitioner::RemoveTransition;
        st.viewBounds = view->boundingRect();
        if (transitioner)
            st.transition = transitioner->removeTransition;
        break;
    default:
        Q_UNREACHABLE();
        break;
    }

    return st;
}

//  from ../qtdeclarative/src/quicktemplates/qquickstacktransition.cpp, line 81, as local:qquickstacktransition.cpp:operationTransition
static QQuickStackView::Operation operationTransition(QQuickStackView::Operation operation, QQuickStackView::Operation transition)
{
    if (operation == QQuickStackView::Immediate || operation == QQuickStackView::Transition)
        return transition;
    return operation;
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackview_p.cpp, line 53, as local:qquickstackview_p.cpp:initProperties
static bool initProperties(QQuickStackElement *element, const QV4::Value &props, QQmlV4FunctionPtr args)
{
    if (props.isObject()) {
        const QV4::QObjectWrapper *wrapper = props.as<QV4::QObjectWrapper>();
        if (!wrapper) {
            QV4::ExecutionEngine *v4 = args->v4engine();
            element->properties.set(v4, props);
            element->qmlCallingContext.set(v4, v4->qmlContext());
            return true;
        }
    }
    return false;
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackview_p.cpp, line 173, as local:qquickstackview_p.cpp:resolvedUrl
static QUrl resolvedUrl(const QUrl &url, const QQmlRefPointer<QQmlContextData> &context)
{
    if (url.isRelative())
        return context->resolvedUrl(url);
    return url;
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackelement.cpp, line 305, as _ZN18QQuickStackElement10setVisibleEb
inline void QQuickStackElement::setVisible(bool visible)
{
#if QT_CONFIG(quick_viewtransitions)
    QQuickStackViewAttached *attached = attachedStackObject(this);
#endif
    if (!item
#if QT_CONFIG(quick_viewtransitions)
            || (attached && QQuickStackViewAttachedPrivate::get(attached)->explicitVisible)
#endif
            )
        return;

    item->setVisible(visible);
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackelement.cpp, line 135, as _ZN18QQuickStackElement16fromStackViewArgEP10QQmlEngineP15QQuickStackView18QQuickStackViewArg
inline QQuickStackElement *QQuickStackElement::fromStackViewArg(
        QQmlEngine *engine, QQuickStackView *view, QQuickStackViewArg arg)
{
    QQuickStackElement *element = new QQuickStackElement;
#if QT_CONFIG(quick_viewtransitions)
    element->item = arg.mItem;
    if (element->item) {
        element->originalParent = element->item->parentItem();

        Q_ASSERT(!arg.mComponent);
        Q_ASSERT(!arg.mUrl.isValid());
    } else
#endif
    if (arg.mComponent) {
        element->component = arg.mComponent;

        Q_ASSERT(!arg.mUrl.isValid());
    } else if (arg.mUrl.isValid()) {
        element->component = new QQmlComponent(engine, arg.mUrl, view);
        element->ownComponent = true;
    } else {
        qFatal("No Item, Component or URL set on arg passed to fromStrictArg");
    }
    return element;
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackelement.cpp, line 161, as _ZN18QQuickStackElement4loadEPN3QV415ExecutionEngineEP15QQuickStackView
inline bool QQuickStackElement::load(QV4::ExecutionEngine *v4, QQuickStackView *parent)
{
    setView(parent);
    if (init)
        return item;

    if (!item) {
        ownItem = true;

        if (component->isLoading()) {
            QObject::connect(component, &QQmlComponent::statusChanged, component,
                             [this](QQmlComponent::Status status) {
                if (status == QQmlComponent::Ready)
                    load(component->engine()->handle(), view);
                else if (status == QQmlComponent::Error)
                    QQuickStackViewPrivate::get(view)->warn(component->errorString().trimmed());
            });
            return true;
        }

        QQmlContext *context = component->creationContext();
        if (!context)
            context = qmlContext(parent);

        QQuickStackIncubator incubator(this);
        component->create(incubator, context);
        if (component->isError())
            QQuickStackViewPrivate::get(parent)->warn(component->errorString().trimmed());
    } else {
        initialize(v4, /*required properties=*/nullptr);
    }
    return item;
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackelement.cpp, line 346, as _ZN18QQuickStackElement15startTransitionEP26QQuickItemViewTransitionerN15QQuickStackView6StatusE
#if QT_CONFIG(quick_viewtransitions)
inline void QQuickStackElement::startTransition(QQuickItemViewTransitioner *transitioner, QQuickStackView::Status status)
{
    setStatus(status);
    if (transitioner)
        QQuickItemViewTransitionableItem::startTransition(transitioner, index);
}
#endif  // QT_CONFIG(quick_viewtransitions)

//  from ../qtdeclarative/src/quicktemplates/qquickstackelement.cpp, line 327, as _ZN18QQuickStackElement17prepareTransitionEP26QQuickItemViewTransitionerRK6QRectF
#if QT_CONFIG(quick_viewtransitions)
inline bool QQuickStackElement::prepareTransition(QQuickItemViewTransitioner *transitioner, const QRectF &viewBounds)
{
    if (transitioner) {
        if (item) {
            QQuickAnchors *anchors = QQuickItemPrivate::get(item)->_anchors;
            // TODO: expose QQuickAnchorLine so we can test for other conflicting anchors
            if (anchors && (anchors->fill() || anchors->centerIn()))
                qmlWarning(item) << "StackView has detected conflicting anchors. Transitions may not execute properly.";
        }

        // TODO: add force argument to QQuickItemViewTransitionableItem::prepareTransition()?
        nextTransitionToSet = true;
        nextTransitionFromSet = true;
        nextTransitionFrom += QPointF(1, 1);
        return QQuickItemViewTransitionableItem::prepareTransition(transitioner, index, viewBounds);
    }
    return false;
}
#endif  // QT_CONFIG(quick_viewtransitions)

//  from ../qtdeclarative/src/quicktemplates/qquickstackelement.cpp, line 353, as _ZN18QQuickStackElement18completeTransitionEP16QQuickTransition
#if QT_CONFIG(quick_viewtransitions)
inline void QQuickStackElement::completeTransition(QQuickTransition *quickTransition)
{
    QQuickItemViewTransitionableItem::completeTransition(quickTransition);
}
#endif  // QT_CONFIG(quick_viewtransitions)

//  from ../qtdeclarative/src/quicktemplates/qquickstackelement.cpp, line 321, as _ZN18QQuickStackElement24transitionNextRepositionEP26QQuickItemViewTransitionerNS0_14TransitionTypeEb
#if QT_CONFIG(quick_viewtransitions)
inline void QQuickStackElement::transitionNextReposition(QQuickItemViewTransitioner *transitioner, QQuickItemViewTransitioner::TransitionType type, bool asTarget)
{
    if (transitioner)
        transitioner->transitionNextReposition(this, type, asTarget);
}
#endif  // QT_CONFIG(quick_viewtransitions)

//  from ../qtdeclarative/src/quicktemplates/qquickstacktransition.cpp, line 88, as _ZN21QQuickStackTransition7popExitEN15QQuickStackView9OperationEP18QQuickStackElementPS0_
inline QQuickStackTransition QQuickStackTransition::popExit(QQuickStackView::Operation operation, QQuickStackElement *element, QQuickStackView *view)
{
    return exitTransition(operationTransition(operation, QQuickStackView::PopTransition), element, view);
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackview_p.cpp, line 395, as _ZN22QQuickStackViewPrivate26viewItemTransitionFinishedEP32QQuickItemViewTransitionableItem
#if QT_CONFIG(quick_viewtransitions)
inline void QQuickStackViewPrivate::viewItemTransitionFinished(QQuickItemViewTransitionableItem *transitionable)
{
    QQuickStackElement *element = static_cast<QQuickStackElement *>(transitionable);
    if (element->status == QQuickStackView::Activating) {
        element->setStatus(QQuickStackView::Active);
    } else if (element->status == QQuickStackView::Deactivating) {
        element->setStatus(QQuickStackView::Inactive);
        QQuickStackElement *existingElement = element->item ? findElement(element->item) : nullptr;
        // If a different element with the same item is found,
        // do not call setVisible(false) since it needs to be visible.
        if (!existingElement || element == existingElement)
            element->setVisible(false);
        if (element->removal || element->isPendingRemoval())
            removed += element;
    }

    if (transitioner && transitioner->runningJobs.isEmpty()) {
        // ~QQuickStackElement() emits QQuickStackViewAttached::removed(), which may be used
        // to modify the stack. Set the status first and make a copy of the destroyable stack
        // elements to exclude any modifications that may happen during qDeleteAll(). (QTBUG-62153)
        setBusy(false);
        QList<QQuickStackElement*> removedElements = removed;
        removed.clear();

        for (QQuickStackElement *removedElement : std::as_const(removedElements)) {
            // If an element with the same item is found in the active stack list,
            // forget about the item so that we don't hide it.
            if (removedElement->item && findElement(removedElement->item)) {
                QQuickItemPrivate::get(removedElement->item)->removeItemChangeListener(removedElement, QQuickItemPrivate::Destroyed);
                removedElement->item = nullptr;
            }
        }

        qDeleteAll(removedElements);
    }

    removing.remove(element);
}
#endif  // QT_CONFIG(quick_viewtransitions)

//  from ../qtdeclarative/src/quicktemplates/qquickstackelement.cpp, line 53, as _ZN18QQuickStackElementC1Ev
inline QQuickStackElement::QQuickStackElement()
#if QT_CONFIG(quick_viewtransitions)
    : QQuickItemViewTransitionableItem(nullptr)
#endif
{
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackelement.cpp, line 206, as _ZN18QQuickStackElement10initializeEPN3QV415ExecutionEngineEP18RequiredProperties
inline void QQuickStackElement::initialize(
        QV4::ExecutionEngine *v4, RequiredProperties *requiredProperties)
{
    if (!item || init)
        return;

    QQuickItemPrivate *p = QQuickItemPrivate::get(item);
    if (!(widthValid = p->widthValid()))
        item->setWidth(view->width());
    if (!(heightValid = p->heightValid()))
        item->setHeight(view->height());
    item->setParentItem(view);

    if (!properties.isUndefined()) {
        QV4::Scope scope(v4);
        Q_ASSERT(scope.engine);
        QV4::ScopedValue ipv(scope, properties.value());
        QV4::Scoped<QV4::QmlContext> qmlContext(scope, qmlCallingContext.value());
        QV4::ScopedValue qmlObject(scope, QV4::QObjectWrapper::wrap(scope.engine, item));
        QQmlComponentPrivate::setInitialProperties(
            scope.engine, qmlContext, qmlObject, ipv, requiredProperties, item,
            component ? QQmlComponentPrivate::get(component)->creator() : nullptr);
        properties.clear();
    }

    if (requiredProperties && !requiredProperties->empty()) {
        QString error;
        for (const auto &property: *requiredProperties) {
            error += QLatin1String("Property %1 was marked as required but not set.\n")
                    .arg(property.propertyName);
        }
        QQuickStackViewPrivate::get(view)->warn(error);
        item = nullptr;
    } else {
        p->addItemChangeListener(this, QQuickItemPrivate::Destroyed);
    }

    init = true;
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackelement.cpp, line 259, as _ZN18QQuickStackElement7setViewEP15QQuickStackView
inline void QQuickStackElement::setView(QQuickStackView *value)
{
    if (view == value)
        return;

    view = value;
#if QT_CONFIG(quick_viewtransitions)
    QQuickStackViewAttached *attached = attachedStackObject(this);
    if (attached)
        emit attached->viewChanged();
#endif
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackelement.cpp, line 195, as _ZN18QQuickStackElement8incubateEPN3QV415ExecutionEngineEP7QObjectP18RequiredProperties
inline void QQuickStackElement::incubate(
        QV4::ExecutionEngine *v4, QObject *object, RequiredProperties *requiredProperties)
{
    item = qmlobject_cast<QQuickItem *>(object);
    if (item) {
        QQmlEngine::setObjectOwnership(item, QQmlEngine::CppOwnership);
        item->setParent(view);
        initialize(v4, requiredProperties);
    }
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackelement.cpp, line 60, as _ZN18QQuickStackElementD1Ev
inline QQuickStackElement::~QQuickStackElement()
{
#if QT_CONFIG(quick_viewtransitions)
    if (item)
        QQuickItemPrivate::get(item)->removeItemChangeListener(this, QQuickItemPrivate::Destroyed);
#endif

    if (ownComponent)
        delete component;

#if QT_CONFIG(quick_viewtransitions)
    QQuickStackViewAttached *attached = attachedStackObject(this);
    if (item) {
        if (ownItem) {
            item->setParentItem(nullptr);
            item->deleteLater();
            item = nullptr;
        } else {
            setVisible(false);
            if (!widthValid)
                item->resetWidth();
            if (!heightValid)
                item->resetHeight();
            if (item->parentItem() != originalParent) {
                item->setParentItem(originalParent);
            } else {
                if (attached)
                    QQuickStackViewAttachedPrivate::get(attached)->itemParentChanged(item, nullptr);
            }
        }
    }

    if (attached)
        emit attached->removed();
#endif
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackelement.cpp, line 359, as _ZN18QQuickStackElement13itemDestroyedEP10QQuickItem
inline void QQuickStackElement::itemDestroyed(QQuickItem *)
{
#if QT_CONFIG(quick_viewtransitions)
    item = nullptr;
#endif
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackview_p.cpp, line 23, as _ZN22QQuickStackViewPrivate4warnERK7QString
inline void QQuickStackViewPrivate::warn(const QString &error)
{
    Q_Q(QQuickStackView);
    if (operation.isEmpty())
        qmlWarning(q) << error;
    else
        qmlWarning(q) << operation << ": " << error;
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackview_p.cpp, line 32, as _ZN22QQuickStackViewPrivate18warnOfInterruptionERK7QString
inline void QQuickStackViewPrivate::warnOfInterruption(const QString &attemptedOperation)
{
    Q_Q(QQuickStackView);
    qmlWarning(q) << "cannot " << attemptedOperation << " while already in the process of completing a " << operation;
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackview_p.cpp, line 38, as _ZN22QQuickStackViewPrivate14setCurrentItemEP18QQuickStackElement
inline void QQuickStackViewPrivate::setCurrentItem(QQuickStackElement *element)
{
    Q_Q(QQuickStackView);
    QQuickItem *item = element ? element->item : nullptr;
    if (currentItem == item)
        return;

    currentItem = item;
    if (element)
        element->setVisible(true);
    if (item)
        item->setFocus(true);
    emit q->currentItemChanged();
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackview_p.cpp, line 113, as _ZN22QQuickStackViewPrivate13parseElementsEP10QQmlEngineRK5QListI18QQuickStackViewArgE
inline QList<QQuickStackElement *> QQuickStackViewPrivate::parseElements(
        QQmlEngine *engine, const QList<QQuickStackViewArg> &args)
{
    Q_Q(QQuickStackView);
    QList<QQuickStackElement *> stackElements;
    for (int i = 0; i < args.size(); ++i) {
        const QQuickStackViewArg &arg = args.at(i);
        QVariantMap properties;
        // Look ahead at the next arg in case it contains properties for this
        // Item/Component/URL.
        if (i < args.size() - 1) {
            const QQuickStackViewArg &nextArg = args.at(i + 1);
            // If mProperties isn't empty, the user passed properties.
            // If it is empty, but mItem, mComponent and mUrl also are,
            // then they passed an empty property map.
            if (!nextArg.mProperties.isEmpty()
                    || (!nextArg.mItem && !nextArg.mComponent && !nextArg.mUrl.isValid())) {
                properties = nextArg.mProperties;
                ++i;
            }
        }

        // Remove any items that are already in the stack, as they can't be in two places at once.
        if (findElement(arg.mItem))
            continue;

        // We look ahead one index for each Item/Component/URL, so if this arg is
        // a property map, the user has passed two or more in a row.
        if (!arg.mProperties.isEmpty()) {
            qmlWarning(q) << "Properties must come after an Item, Component or URL";
            return {};
        }

        QQuickStackElement *element = QQuickStackElement::fromStackViewArg(engine, q, arg);
        QV4::ExecutionEngine *v4Engine = engine->handle();
        element->properties.set(v4Engine, v4Engine->fromVariant(properties));
        element->qmlCallingContext.set(v4Engine, v4Engine->qmlContext());
        stackElements.append(element);
    }
    return stackElements;
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackview_p.cpp, line 155, as _ZNK22QQuickStackViewPrivate11findElementEP10QQuickItem
inline QQuickStackElement *QQuickStackViewPrivate::findElement(QQuickItem *item) const
{
    if (item) {
        for (QQuickStackElement *e : std::as_const(elements)) {
            if (e->item == item)
                return e;
        }
    }
    return nullptr;
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackview_p.cpp, line 166, as _ZNK22QQuickStackViewPrivate11findElementERKN3QV45ValueE
inline QQuickStackElement *QQuickStackViewPrivate::findElement(const QV4::Value &value) const
{
    if (const QV4::QObjectWrapper *o = value.as<QV4::QObjectWrapper>())
        return findElement(qobject_cast<QQuickItem *>(o->object()));
    return nullptr;
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackview_p.cpp, line 234, as _ZN22QQuickStackViewPrivate11popElementsEPN3QV415ExecutionEngineEP18QQuickStackElement
inline bool QQuickStackViewPrivate::popElements(QV4::ExecutionEngine *v4, QQuickStackElement *element)
{
    Q_Q(QQuickStackView);
    while (elements.size() > 1 && elements.top() != element) {
        delete elements.pop();
        if (!element)
            break;
    }
    return elements.top()->load(v4, q);
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackview_p.cpp, line 336, as _ZN22QQuickStackViewPrivate18ensureTransitionerEv
#if QT_CONFIG(quick_viewtransitions)
inline void QQuickStackViewPrivate::ensureTransitioner()
{
    if (!transitioner) {
        transitioner = new QQuickItemViewTransitioner;
        transitioner->setChangeListener(this);
    }
}
#endif  // QT_CONFIG(quick_viewtransitions)

//  from ../qtdeclarative/src/quicktemplates/qquickstackview_p.cpp, line 435, as _ZN22QQuickStackViewPrivate7setBusyEb
inline void QQuickStackViewPrivate::setBusy(bool b)
{
    Q_Q(QQuickStackView);
    if (busy == b)
        return;

    busy = b;
    q->setFiltersChildMouseEvents(busy);
    emit q->busyChanged();
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackview_p.cpp, line 446, as _ZN22QQuickStackViewPrivate11depthChangeEii
inline void QQuickStackViewPrivate::depthChange(int newDepth, int oldDepth)
{
    Q_Q(QQuickStackView);
    if (newDepth == oldDepth)
        return;

    emit q->depthChanged();
    if (newDepth == 0 || oldDepth == 0)
        emit q->emptyChanged();
}

//  from ../qtdeclarative/src/quicktemplates/qquickstacktransition.cpp, line 45, as local:qquickstacktransition.cpp:enterTransition
static QQuickStackTransition enterTransition(QQuickStackView::Operation operation, QQuickStackElement *element, QQuickStackView *view)
{
    QQuickStackTransition st;
    st.status = QQuickStackView::Activating;
    st.element = element;

    const QQuickItemViewTransitioner *transitioner = QQuickStackViewPrivate::get(view)->transitioner;

    switch (operation) {
    case QQuickStackView::PushTransition:
        st.target = true;
        st.type = QQuickItemViewTransitioner::AddTransition;
        st.viewBounds = view->boundingRect();
        if (transitioner)
            st.transition = transitioner->addTransition;
        break;
    case QQuickStackView::ReplaceTransition:
        st.target = true;
        st.type = QQuickItemViewTransitioner::MoveTransition;
        st.viewBounds = view->boundingRect();
        if (transitioner)
            st.transition = transitioner->moveTransition;
        break;
    case QQuickStackView::PopTransition:
        st.type = QQuickItemViewTransitioner::RemoveTransition;
        if (transitioner)
            st.transition = transitioner->removeDisplacedTransition;
        break;
    default:
        Q_UNREACHABLE();
        break;
    }

    return st;
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackview_p.cpp, line 180, as local:qquickstackview_p.cpp:resolvedUrl@180
static QString resolvedUrl(const QString &str, const QQmlRefPointer<QQmlContextData> &context)
{
    QUrl url(str);
    if (url.isRelative())
        return context->resolvedUrl(url).toString();
    return str;
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackelement.cpp, line 115, as _ZN18QQuickStackElement10fromObjectEP7QObjectP15QQuickStackViewP7QString
inline QQuickStackElement *QQuickStackElement::fromObject(QObject *object, QQuickStackView *view, QString *error)
{
    Q_UNUSED(view);
    QQmlComponent *component = qobject_cast<QQmlComponent *>(object);
    QQuickItem *item = qobject_cast<QQuickItem *>(object);
    if (!component && !item) {
        *error = QQmlMetaType::prettyTypeName(object) + QStringLiteral(" is not supported. Must be Item or Component.");
        return nullptr;
    }

    QQuickStackElement *element = new QQuickStackElement;
    element->component = qobject_cast<QQmlComponent *>(object);
#if QT_CONFIG(quick_viewtransitions)
    element->item = qobject_cast<QQuickItem *>(object);
    if (element->item)
        element->originalParent = element->item->parentItem();
#endif
    return element;
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackelement.cpp, line 97, as _ZN18QQuickStackElement10fromStringEP10QQmlEngineRK7QStringP15QQuickStackViewPS2_
inline QQuickStackElement *QQuickStackElement::fromString(
        QQmlEngine *engine, const QString &str, QQuickStackView *view, QString *error)
{
    QUrl url(str);
    if (!url.isValid()) {
        *error = QStringLiteral("invalid url: ") + str;
        return nullptr;
    }

    if (url.isRelative())
        url = qmlContext(view)->resolvedUrl(url);

    QQuickStackElement *element = new QQuickStackElement;
    element->component = new QQmlComponent(engine, url, view);
    element->ownComponent = true;
    return element;
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackelement.cpp, line 246, as _ZN18QQuickStackElement8setIndexEi
inline void QQuickStackElement::setIndex(int value)
{
    if (index == value)
        return;

    index = value;
#if QT_CONFIG(quick_viewtransitions)
    QQuickStackViewAttached *attached = attachedStackObject(this);
    if (attached)
        emit attached->indexChanged();
#endif
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackelement.cpp, line 272, as _ZN18QQuickStackElement9setStatusEN15QQuickStackView6StatusE
inline void QQuickStackElement::setStatus(QQuickStackView::Status value)
{
    if (status == value)
        return;

    status = value;
#if QT_CONFIG(quick_viewtransitions)
    QQuickStackViewAttached *attached = attachedStackObject(this);
    if (!attached)
        return;

    switch (value) {
    case QQuickStackView::Inactive:
        emit attached->deactivated();
        break;
    case QQuickStackView::Deactivating:
        emit attached->deactivating();
        break;
    case QQuickStackView::Activating:
        emit attached->activating();
        break;
    case QQuickStackView::Active:
        emit attached->activated();
        break;
    default:
        Q_UNREACHABLE();
        break;
    }

    emit attached->statusChanged();
#endif
}

//  from ../qtdeclarative/src/quicktemplates/qquickstacktransition.cpp, line 93, as _ZN21QQuickStackTransition8popEnterEN15QQuickStackView9OperationEP18QQuickStackElementPS0_
inline QQuickStackTransition QQuickStackTransition::popEnter(QQuickStackView::Operation operation, QQuickStackElement *element, QQuickStackView *view)
{
    return enterTransition(operationTransition(operation, QQuickStackView::PopTransition), element, view);
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackview_p.cpp, line 67, as _ZN22QQuickStackViewPrivate13parseElementsEiP14QQmlV4FunctionP5QListI7QStringE
inline QList<QQuickStackElement *> QQuickStackViewPrivate::parseElements(int from, QQmlV4FunctionPtr args, QStringList *errors)
{
    QV4::ExecutionEngine *v4 = args->v4engine();
    auto context = v4->callingQmlContext();
    QV4::Scope scope(v4);

    QList<QQuickStackElement *> elements;

    int argc = args->length();
    for (int i = from; i < argc; ++i) {
        QV4::ScopedValue arg(scope, (*args)[i]);
        if (QV4::ArrayObject *array = arg->as<QV4::ArrayObject>()) {
            const uint len = uint(array->getLength());
            for (uint j = 0; j < len; ++j) {
                QString error;
                QV4::ScopedValue value(scope, array->get(j));
                QQuickStackElement *element = createElement(value, context, &error);
                if (element) {
                    if (j < len - 1) {
                        QV4::ScopedValue props(scope, array->get(j + 1));
                        if (initProperties(element, props, args))
                            ++j;
                    }
                    elements += element;
                } else if (!error.isEmpty()) {
                    *errors += error;
                }
            }
        } else {
            QString error;
            QQuickStackElement *element = createElement(arg, context, &error);
            if (element) {
                if (i < argc - 1) {
                    QV4::ScopedValue props(scope, (*args)[i + 1]);
                    if (initProperties(element, props, args))
                        ++i;
                }
                elements += element;
            } else if (!error.isEmpty()) {
                *errors += error;
            }
        }
    }
    return elements;
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackview_p.cpp, line 188, as _ZN22QQuickStackViewPrivate13createElementERKN3QV45ValueERK14QQmlRefPointerI15QQmlContextDataEP7QString
inline QQuickStackElement *QQuickStackViewPrivate::createElement(
        const QV4::Value &value, const QQmlRefPointer<QQmlContextData> &context, QString *error)
{
    Q_Q(QQuickStackView);
    if (const QV4::String *s = value.as<QV4::String>())
        return QQuickStackElement::fromString(
                s->engine()->qmlEngine(), resolvedUrl(s->toQString(), context), q, error);
    if (const QV4::QObjectWrapper *o = value.as<QV4::QObjectWrapper>())
        return QQuickStackElement::fromObject(o->object(), q, error);
    if (const QV4::UrlObject *u = value.as<QV4::UrlObject>())
        return QQuickStackElement::fromString(
                u->engine()->qmlEngine(), resolvedUrl(u->href(), context), q, error);

    if (const QV4::Object *o = value.as<QV4::Object>()) {
        const QVariant data = QV4::ExecutionEngine::toVariant(value, QMetaType::fromType<QUrl>());
        if (data.typeId() == QMetaType::QUrl) {
            return QQuickStackElement::fromString(
                    o->engine()->qmlEngine(), resolvedUrl(data.toUrl(), context).toString(), q,
                    error);
        }
    }

    return nullptr;
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackview_p.cpp, line 213, as _ZN22QQuickStackViewPrivate12pushElementsEPN3QV415ExecutionEngineERK5QListIP18QQuickStackElementE
inline bool QQuickStackViewPrivate::pushElements(
        QV4::ExecutionEngine *v4, const QList<QQuickStackElement *> &elems)
{
    Q_Q(QQuickStackView);
    if (!elems.isEmpty()) {
        for (QQuickStackElement *e : elems) {
            e->setIndex(elements.size());
            elements += e;
        }
        return elements.top()->load(v4, q);
    }
    return false;
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackview_p.cpp, line 227, as _ZN22QQuickStackViewPrivate11pushElementEPN3QV415ExecutionEngineEP18QQuickStackElement
inline bool QQuickStackViewPrivate::pushElement(QV4::ExecutionEngine *v4, QQuickStackElement *element)
{
    if (element)
        return pushElements(v4, QList<QQuickStackElement *>() << element);
    return false;
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackview_p.cpp, line 245, as _ZN22QQuickStackViewPrivate15replaceElementsEPN3QV415ExecutionEngineEP18QQuickStackElementRK5QListIS4_E
inline bool QQuickStackViewPrivate::replaceElements(
        QV4::ExecutionEngine *v4, QQuickStackElement *target,
        const QList<QQuickStackElement *> &elems)
{
    if (target) {
        while (!elements.isEmpty()) {
            QQuickStackElement* top = elements.pop();
            delete top;
            if (top == target)
                break;
        }
    }
    return pushElements(v4, elems);
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackview_p.cpp, line 260, as _ZN22QQuickStackViewPrivate9popToItemEPN3QV415ExecutionEngineEP10QQuickItemN15QQuickStackView9OperationENS_17CurrentItemPolicyE
inline QQuickItem *QQuickStackViewPrivate::popToItem(
        QV4::ExecutionEngine *v4, QQuickItem *item, QQuickStackView::Operation operation,
        CurrentItemPolicy currentItemPolicy)
{
    const QString operationName = QStringLiteral("pop");
    if (modifyingElements) {
        warnOfInterruption(operationName);
        return nullptr;
    }

    QScopedValueRollback<bool> modifyingElementsRollback(modifyingElements, true);
    QScopedValueRollback<QString> operationNameRollback(this->operation, operationName);
    if (elements.isEmpty()) {
        warn(QStringLiteral("no items to pop"));
        return nullptr;
    }

    if (!item) {
        warn(QStringLiteral("item cannot be null"));
        return nullptr;
    }

    const int oldDepth = elements.size();
    QQuickStackElement *exit = elements.pop();
    // top() here will be the item below the previously current item, since we just popped above.
    QQuickStackElement *enter = elements.top();

    bool nothingToDo = false;
    if (item != currentItem) {
        if (!item) {
            // Popping down to the first item.
            enter = elements.value(0);
        } else {
            // Popping down to an arbitrary item.
            enter = findElement(item);
            if (!enter) {
                warn(QStringLiteral("can't find item to pop: ") + QDebug::toString(item));
                nothingToDo = true;
            }
        }
    } else {
        if (currentItemPolicy == CurrentItemPolicy::DoNotPop) {
            // popToItem was called with the currentItem, which means there are no items
            // to pop because it's already at the top.
            nothingToDo = true;
        }
        // else: popToItem was called by popCurrentItem, and so we _should_ pop.
    }
    if (nothingToDo) {
        // Restore the element we popped earlier.
        elements.push(exit);
        return nullptr;
    }

    QQuickItem *previousItem = nullptr;
    if (popElements(v4, enter)) {
        if (exit) {
            exit->removal = true;
            removing.insert(exit);
            previousItem = exit->item;
        }
        depthChange(elements.size(), oldDepth);
#if QT_CONFIG(quick_viewtransitions)
        Q_Q(QQuickStackView);
        startTransition(QQuickStackTransition::popExit(operation, exit, q),
            QQuickStackTransition::popEnter(operation, enter, q),
            operation == QQuickStackView::Immediate);
#else
        Q_UNUSED(operation);
#endif
        setCurrentItem(enter);
    }
    return previousItem;
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackview_p.cpp, line 344, as _ZN22QQuickStackViewPrivate15startTransitionERK21QQuickStackTransitionS2_b
#if QT_CONFIG(quick_viewtransitions)
inline void QQuickStackViewPrivate::startTransition(const QQuickStackTransition &first, const QQuickStackTransition &second, bool immediate)
{
    if (first.element)
        first.element->transitionNextReposition(transitioner, first.type, first.target);
    if (second.element)
        second.element->transitionNextReposition(transitioner, second.type, second.target);

    if (first.element) {
        // Let the check for immediate happen after prepareTransition() is
        // called, because we need the prepared transition in both branches.
        // Same for the second element.
        if (!first.element->item || !first.element->prepareTransition(transitioner, first.viewBounds) || immediate)
            completeTransition(first.element, first.transition, first.status);
        else
            first.element->startTransition(transitioner, first.status);
    }
    if (second.element) {
        if (!second.element->item || !second.element->prepareTransition(transitioner, second.viewBounds) || immediate)
            completeTransition(second.element, second.transition, second.status);
        else
            second.element->startTransition(transitioner, second.status);
    }

    if (transitioner) {
        setBusy(!transitioner->runningJobs.isEmpty());
        transitioner->resetTargetLists();
    }
}
#endif  // QT_CONFIG(quick_viewtransitions)

//  from ../qtdeclarative/src/quicktemplates/qquickstackview_p.cpp, line 373, as _ZN22QQuickStackViewPrivate18completeTransitionEP18QQuickStackElementP16QQuickTransitionN15QQuickStackView6StatusE
#if QT_CONFIG(quick_viewtransitions)
inline void QQuickStackViewPrivate::completeTransition(QQuickStackElement *element, QQuickTransition *transition, QQuickStackView::Status status)
{
    element->setStatus(status);
    if (transition) {
        if (element->prepared) {
            // Here we force reading all the animations, even if the desired
            // transition type is StackView.Immediate. After that we force
            // all the animations to complete immediately, without waiting for
            // the animation timer.
            // This allows us to correctly restore all the properties affected
            // by the push/pop animations.
            ACTION_IF_DELETED(element, element->completeTransition(transition), return);
        } else if (element->item) {
            // At least try to move the item to its desired place. This,
            // however, is only a partly correct solution, because a lot more
            // properties can be affected by the transition
            element->item->setPosition(element->nextTransitionTo);
        }
    }
    viewItemTransitionFinished(element);
}
#endif  // QT_CONFIG(quick_viewtransitions)
//  -----------------------------------------------------------------------

//  A QQuickStackViewPrivate that Python can take functions over in. Every QQuickStackViewPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(quick_viewtransitions)
typedef void (*CuteQQuickStackViewPrivateCall0)(const void *, QQuickItemViewTransitionableItem *, int *);
#endif  // QT_CONFIG(quick_viewtransitions)
#if QT_CONFIG(quicktemplates2_multitouch)
typedef bool (*CuteQQuickStackViewPrivateCall1)(const void *, const QEventPoint *, int *);
#endif  // QT_CONFIG(quicktemplates2_multitouch)
typedef bool (*CuteQQuickStackViewPrivateCall2)(const void *, const QPointF *, ulong, int *);
typedef bool (*CuteQQuickStackViewPrivateCall3)(const void *, const QPointF *, ulong, int *);
typedef bool (*CuteQQuickStackViewPrivateCall4)(const void *, const QPointF *, ulong, int *);
typedef void (*CuteQQuickStackViewPrivateCall5)(const void *, int *);
typedef void (*CuteQQuickStackViewPrivateCall6)(const void *, int *);
typedef void (*CuteQQuickStackViewPrivateCall7)(const void *, int *);
typedef void (*CuteQQuickStackViewPrivateCall8)(const void *, int *);
typedef void * (*CuteQQuickStackViewPrivateCall9)(const void *, int *);
#if QT_CONFIG(accessibility)
typedef void (*CuteQQuickStackViewPrivateCall10)(const void *, bool, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQQuickStackViewPrivateCall11)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
typedef void (*CuteQQuickStackViewPrivateCall12)(const void *, int *);
typedef void (*CuteQQuickStackViewPrivateCall13)(const void *, int *);
typedef void (*CuteQQuickStackViewPrivateCall14)(const void *, bool, int *);
typedef void (*CuteQQuickStackViewPrivateCall15)(const void *, int *);
typedef void (*CuteQQuickStackViewPrivateCall16)(const void *, bool, int *);
typedef void (*CuteQQuickStackViewPrivateCall17)(const void *, QQuickItem *, int *);
typedef void (*CuteQQuickStackViewPrivateCall18)(const void *, QQuickItem *, int *);
typedef void (*CuteQQuickStackViewPrivateCall19)(const void *, QQuickItem *, const QQuickGeometryChange *, const QRectF *, int *);
typedef void (*CuteQQuickStackViewPrivateCall20)(const void *, QQuickItem *, int *);
typedef void (*CuteQQuickStackViewPrivateCall21)(const void *, QQuickItem *, int, int *);
typedef bool (*CuteQQuickStackViewPrivateCall22)(const void *, int, int *);
typedef qreal (*CuteQQuickStackViewPrivateCall23)(const void *, int *);
typedef qreal (*CuteQQuickStackViewPrivateCall24)(const void *, int *);
typedef const QPalette * (*CuteQQuickStackViewPrivateCall25)(const void *, int *);
typedef void (*CuteQQuickStackViewPrivateCall26)(const void *, QQuickPointerHandler *, int *);
typedef void (*CuteQQuickStackViewPrivateCall27)(const void *, QQuickPointerHandler *, int *);
typedef void * (*CuteQQuickStackViewPrivateCall28)(const void *, const QMetaObject *, int *);
typedef void (*CuteQQuickStackViewPrivateCall29)(const void *, QQuickItem *, bool, int *);
typedef qreal (*CuteQQuickStackViewPrivateCall30)(const void *, int *);
typedef qreal (*CuteQQuickStackViewPrivateCall31)(const void *, int *);
typedef void (*CuteQQuickStackViewPrivateCall32)(const void *, int *);
typedef void (*CuteQQuickStackViewPrivateCall33)(const void *, int *);
typedef bool (*CuteQQuickStackViewPrivateCall34)(const void *, QQuickItem *, int *);
typedef bool (*CuteQQuickStackViewPrivateCall35)(const void *, QPointerEvent *, bool, int *);
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef bool (*CuteQQuickStackViewPrivateCall36)(const void *, QContextMenuEvent *, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef void (*CuteQQuickStackViewPrivateCall37)(const void *, bool, int *);
typedef void * (*CuteQQuickStackViewPrivateCall38)(const void *, int *);
typedef void (*CuteQQuickStackViewPrivateCall39)(const void *, int *);
typedef void (*CuteQQuickStackViewPrivateCall40)(const void *, int, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickStackViewPrivateCall41)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickStackViewPrivate : public QQuickStackViewPrivate {
public:
  using QQuickStackViewPrivate::QQuickStackViewPrivate;
  void *taken[42] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(quick_viewtransitions)
    if (!std::strcmp(key, "_ZN38QQuickItemViewTransitionChangeListener26viewItemTransitionFinishedEP32QQuickItemViewTransitionableItem")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_viewtransitions)
#if QT_CONFIG(quicktemplates2_multitouch)
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate11acceptTouchERK11QEventPoint")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(quicktemplates2_multitouch)
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate11handlePressERK7QPointFm")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate10handleMoveERK7QPointFm")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate13handleReleaseERK7QPointFm")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate12handleUngrabEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate12mirrorChangeEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate16resizeBackgroundEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate13resizeContentEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate14getContentItemEv")) {
      taken[9] = call;
      return true;
    }
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN11QAccessible18ActivationObserver26accessibilityActiveChangedEb")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate14accessibleRoleEv")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate11resolveFontEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate17cancelContentItemEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate18executeContentItemEb")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate16cancelBackgroundEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate17executeBackgroundEb")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate24itemImplicitWidthChangedEP10QQuickItem")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate25itemImplicitHeightChangedEP10QQuickItem")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate19itemGeometryChangedEP10QQuickItem20QQuickGeometryChangeRK6QRectF")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate13itemDestroyedEP10QQuickItem")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate16itemFocusChangedEP10QQuickItemN2Qt11FocusReasonE")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate24setLastFocusChangeReasonEN2Qt11FocusReasonE")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20QQuickControlPrivate15getContentWidthEv")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20QQuickControlPrivate16getContentHeightEv")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20QQuickControlPrivate14defaultPaletteEv")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate17addPointerHandlerEP20QQuickPointerHandler")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate20removePointerHandlerEP20QQuickPointerHandler")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate33attachedPropertyPropagator_parentEPK11QMetaObject")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate25registerAsContainmentMaskEP10QQuickItemb")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate16getImplicitWidthEv")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate17getImplicitHeightEv")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate20implicitWidthChangedEv")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate21implicitHeightChangedEv")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate16transformChangedEP10QQuickItem")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate18handlePointerEventEP13QPointerEventb")) {
      taken[35] = call;
      return true;
    }
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate22handleContextMenuEventEP17QContextMenuEvent")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate10setVisibleEb")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate19createTransformNodeEv")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate12updatePolishEv")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate12dumpItemTreeEi")) {
      taken[40] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[41] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if QT_CONFIG(quick_viewtransitions)
  //  void QQuickStackViewPrivate::viewItemTransitionFinished(QQuickItemVie
  //      wTransitionableItem *item)
  void viewItemTransitionFinished(
      QQuickItemViewTransitionableItem *item) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall0 call = reinterpret_cast<CuteQQuickStackViewPrivateCall0>(taken[0]);
      call(this, item, &handled);
      if (handled) return;
    }
    QQuickStackViewPrivate::viewItemTransitionFinished(item);
  }
#endif  // QT_CONFIG(quick_viewtransitions)

#if QT_CONFIG(quicktemplates2_multitouch)
  //  bool QQuickControlPrivate::acceptTouch(const QTouchEvent::TouchPoint
  //      &point)
  bool acceptTouch(const QTouchEvent::TouchPoint &point) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall1 call = reinterpret_cast<CuteQQuickStackViewPrivateCall1>(taken[1]);
      bool given = call(this, &point, &handled);
      if (handled) return given;
    }
    return QQuickControlPrivate::acceptTouch(point);
  }
#endif  // QT_CONFIG(quicktemplates2_multitouch)

  //  bool QQuickControlPrivate::handlePress(const QPointF &point, ulong
  //      timestamp)
  bool handlePress(const QPointF &point, ulong timestamp) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall2 call = reinterpret_cast<CuteQQuickStackViewPrivateCall2>(taken[2]);
      bool given = call(this, &point, timestamp, &handled);
      if (handled) return given;
    }
    return QQuickControlPrivate::handlePress(point, timestamp);
  }

  //  bool QQuickControlPrivate::handleMove(const QPointF &point, ulong
  //      timestamp)
  bool handleMove(const QPointF &point, ulong timestamp) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall3 call = reinterpret_cast<CuteQQuickStackViewPrivateCall3>(taken[3]);
      bool given = call(this, &point, timestamp, &handled);
      if (handled) return given;
    }
    return QQuickControlPrivate::handleMove(point, timestamp);
  }

  //  bool QQuickControlPrivate::handleRelease(const QPointF &point, ulong
  //      timestamp)
  bool handleRelease(const QPointF &point, ulong timestamp) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall4 call = reinterpret_cast<CuteQQuickStackViewPrivateCall4>(taken[4]);
      bool given = call(this, &point, timestamp, &handled);
      if (handled) return given;
    }
    return QQuickControlPrivate::handleRelease(point, timestamp);
  }

  //  void QQuickControlPrivate::handleUngrab()
  void handleUngrab() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall5 call = reinterpret_cast<CuteQQuickStackViewPrivateCall5>(taken[5]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickControlPrivate::handleUngrab();
  }

  //  void QQuickControlPrivate::mirrorChange()
  void mirrorChange() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall6 call = reinterpret_cast<CuteQQuickStackViewPrivateCall6>(taken[6]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickControlPrivate::mirrorChange();
  }

  //  void QQuickControlPrivate::resizeBackground()
  void resizeBackground() override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall7 call = reinterpret_cast<CuteQQuickStackViewPrivateCall7>(taken[7]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickControlPrivate::resizeBackground();
  }

  //  void QQuickControlPrivate::resizeContent()
  void resizeContent() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall8 call = reinterpret_cast<CuteQQuickStackViewPrivateCall8>(taken[8]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickControlPrivate::resizeContent();
  }

  //  QQuickItem *QQuickControlPrivate::getContentItem()
  QQuickItem *getContentItem() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall9 call = reinterpret_cast<CuteQQuickStackViewPrivateCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQuickItem *>(given);
    }
    return QQuickControlPrivate::getContentItem();
  }

#if QT_CONFIG(accessibility)
  //  void QQuickControlPrivate::accessibilityActiveChanged(bool active)
  void accessibilityActiveChanged(bool active) override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall10 call = reinterpret_cast<CuteQQuickStackViewPrivateCall10>(taken[10]);
      call(this, active, &handled);
      if (handled) return;
    }
    QQuickControlPrivate::accessibilityActiveChanged(active);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessible::Role QQuickControlPrivate::accessibleRole() const
  QAccessible::Role accessibleRole() const override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall11 call = reinterpret_cast<CuteQQuickStackViewPrivateCall11>(taken[11]);
      int given = call(this, &handled);
      if (handled) return static_cast<QAccessible::Role>(given);
    }
    return QQuickControlPrivate::accessibleRole();
  }
#endif  // QT_CONFIG(accessibility)

  //  void QQuickControlPrivate::resolveFont()
  void resolveFont() override {
    if (taken[12]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall12 call = reinterpret_cast<CuteQQuickStackViewPrivateCall12>(taken[12]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickControlPrivate::resolveFont();
  }

  //  void QQuickControlPrivate::cancelContentItem()
  void cancelContentItem() override {
    if (taken[13]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall13 call = reinterpret_cast<CuteQQuickStackViewPrivateCall13>(taken[13]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickControlPrivate::cancelContentItem();
  }

  //  void QQuickControlPrivate::executeContentItem(bool complete)
  void executeContentItem(bool complete) override {
    if (taken[14]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall14 call = reinterpret_cast<CuteQQuickStackViewPrivateCall14>(taken[14]);
      call(this, complete, &handled);
      if (handled) return;
    }
    QQuickControlPrivate::executeContentItem(complete);
  }

  //  void QQuickControlPrivate::cancelBackground()
  void cancelBackground() override {
    if (taken[15]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall15 call = reinterpret_cast<CuteQQuickStackViewPrivateCall15>(taken[15]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickControlPrivate::cancelBackground();
  }

  //  void QQuickControlPrivate::executeBackground(bool complete)
  void executeBackground(bool complete) override {
    if (taken[16]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall16 call = reinterpret_cast<CuteQQuickStackViewPrivateCall16>(taken[16]);
      call(this, complete, &handled);
      if (handled) return;
    }
    QQuickControlPrivate::executeBackground(complete);
  }

  //  void QQuickControlPrivate::itemImplicitWidthChanged(QQuickItem *item)
  void itemImplicitWidthChanged(QQuickItem *item) override {
    if (taken[17]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall17 call = reinterpret_cast<CuteQQuickStackViewPrivateCall17>(taken[17]);
      call(this, item, &handled);
      if (handled) return;
    }
    QQuickControlPrivate::itemImplicitWidthChanged(item);
  }

  //  void QQuickControlPrivate::itemImplicitHeightChanged(QQuickItem
  //      *item)
  void itemImplicitHeightChanged(QQuickItem *item) override {
    if (taken[18]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall18 call = reinterpret_cast<CuteQQuickStackViewPrivateCall18>(taken[18]);
      call(this, item, &handled);
      if (handled) return;
    }
    QQuickControlPrivate::itemImplicitHeightChanged(item);
  }

  //  void QQuickControlPrivate::itemGeometryChanged(QQuickItem *item,
  //      QQuickGeometryChange change, const QRectF &diff)
  void itemGeometryChanged(
      QQuickItem *item,
      QQuickGeometryChange change,
      const QRectF &diff) override {
    if (taken[19]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall19 call = reinterpret_cast<CuteQQuickStackViewPrivateCall19>(taken[19]);
      call(this, item, &change, &diff, &handled);
      if (handled) return;
    }
    QQuickControlPrivate::itemGeometryChanged(item, change, diff);
  }

  //  void QQuickControlPrivate::itemDestroyed(QQuickItem *item)
  void itemDestroyed(QQuickItem *item) override {
    if (taken[20]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall20 call = reinterpret_cast<CuteQQuickStackViewPrivateCall20>(taken[20]);
      call(this, item, &handled);
      if (handled) return;
    }
    QQuickControlPrivate::itemDestroyed(item);
  }

  //  void QQuickControlPrivate::itemFocusChanged(QQuickItem *item,
  //      Qt::FocusReason reason)
  void itemFocusChanged(QQuickItem *item, Qt::FocusReason reason) override {
    if (taken[21]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall21 call = reinterpret_cast<CuteQQuickStackViewPrivateCall21>(taken[21]);
      call(this, item, static_cast<int>(reason), &handled);
      if (handled) return;
    }
    QQuickControlPrivate::itemFocusChanged(item, reason);
  }

  //  bool QQuickControlPrivate::setLastFocusChangeReason(Qt::FocusReason
  //      a0)
  bool setLastFocusChangeReason(Qt::FocusReason a0) override {
    if (taken[22]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall22 call = reinterpret_cast<CuteQQuickStackViewPrivateCall22>(taken[22]);
      bool given = call(this, static_cast<int>(a0), &handled);
      if (handled) return given;
    }
    return QQuickControlPrivate::setLastFocusChangeReason(a0);
  }

  //  qreal QQuickControlPrivate::getContentWidth() const
  qreal getContentWidth() const override {
    if (taken[23]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall23 call = reinterpret_cast<CuteQQuickStackViewPrivateCall23>(taken[23]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickControlPrivate::getContentWidth();
  }

  //  qreal QQuickControlPrivate::getContentHeight() const
  qreal getContentHeight() const override {
    if (taken[24]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall24 call = reinterpret_cast<CuteQQuickStackViewPrivateCall24>(taken[24]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickControlPrivate::getContentHeight();
  }

  //  QPalette QQuickControlPrivate::defaultPalette() const
  QPalette defaultPalette() const override {
    if (taken[25]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall25 call = reinterpret_cast<CuteQQuickStackViewPrivateCall25>(taken[25]);
      const QPalette * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQuickControlPrivate::defaultPalette();
  }

  //  void QQuickItemPrivate::addPointerHandler(QQuickPointerHandler *h)
  void addPointerHandler(QQuickPointerHandler *h) override {
    if (taken[26]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall26 call = reinterpret_cast<CuteQQuickStackViewPrivateCall26>(taken[26]);
      call(this, h, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::addPointerHandler(h);
  }

  //  void QQuickItemPrivate::removePointerHandler(QQuickPointerHandler *h)
  void removePointerHandler(QQuickPointerHandler *h) override {
    if (taken[27]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall27 call = reinterpret_cast<CuteQQuickStackViewPrivateCall27>(taken[27]);
      call(this, h, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::removePointerHandler(h);
  }

  //  QtPrivate::QQuickAttachedPropertyPropagator
  //      *QQuickItemPrivate::attachedPropertyPropagator_parent(const
  //      QMetaObject *attachedType)
  QtPrivate::QQuickAttachedPropertyPropagator *attachedPropertyPropagator_parent(
      const QMetaObject *attachedType) override {
    if (taken[28]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall28 call = reinterpret_cast<CuteQQuickStackViewPrivateCall28>(taken[28]);
      void * given = call(this, attachedType, &handled);
      if (handled) return static_cast<QtPrivate::QQuickAttachedPropertyPropagator *>(given);
    }
    return QQuickItemPrivate::attachedPropertyPropagator_parent(attachedType);
  }

  //  void QQuickItemPrivate::registerAsContainmentMask(QQuickItem *a0,
  //      bool a1)
  void registerAsContainmentMask(QQuickItem *a0, bool a1) override {
    if (taken[29]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall29 call = reinterpret_cast<CuteQQuickStackViewPrivateCall29>(taken[29]);
      call(this, a0, a1, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::registerAsContainmentMask(a0, a1);
  }

  //  qreal QQuickItemPrivate::getImplicitWidth() const
  qreal getImplicitWidth() const override {
    if (taken[30]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall30 call = reinterpret_cast<CuteQQuickStackViewPrivateCall30>(taken[30]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::getImplicitWidth();
  }

  //  qreal QQuickItemPrivate::getImplicitHeight() const
  qreal getImplicitHeight() const override {
    if (taken[31]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall31 call = reinterpret_cast<CuteQQuickStackViewPrivateCall31>(taken[31]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::getImplicitHeight();
  }

  //  void QQuickItemPrivate::implicitWidthChanged()
  void implicitWidthChanged() override {
    if (taken[32]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall32 call = reinterpret_cast<CuteQQuickStackViewPrivateCall32>(taken[32]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::implicitWidthChanged();
  }

  //  void QQuickItemPrivate::implicitHeightChanged()
  void implicitHeightChanged() override {
    if (taken[33]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall33 call = reinterpret_cast<CuteQQuickStackViewPrivateCall33>(taken[33]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::implicitHeightChanged();
  }

  //  bool QQuickItemPrivate::transformChanged(QQuickItem *transformedItem)
  bool transformChanged(QQuickItem *transformedItem) override {
    if (taken[34]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall34 call = reinterpret_cast<CuteQQuickStackViewPrivateCall34>(taken[34]);
      bool given = call(this, transformedItem, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::transformChanged(transformedItem);
  }

  //  bool QQuickItemPrivate::handlePointerEvent(QPointerEvent *a0, bool
  //      avoidGrabbers)
  bool handlePointerEvent(QPointerEvent *a0, bool avoidGrabbers) override {
    if (taken[35]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall35 call = reinterpret_cast<CuteQQuickStackViewPrivateCall35>(taken[35]);
      bool given = call(this, a0, avoidGrabbers, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::handlePointerEvent(a0, avoidGrabbers);
  }

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  bool QQuickItemPrivate::handleContextMenuEvent(QContextMenuEvent
  //      *event)
  bool handleContextMenuEvent(QContextMenuEvent *event) override {
    if (taken[36]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall36 call = reinterpret_cast<CuteQQuickStackViewPrivateCall36>(taken[36]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::handleContextMenuEvent(event);
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

  //  void QQuickItemPrivate::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[37]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall37 call = reinterpret_cast<CuteQQuickStackViewPrivateCall37>(taken[37]);
      call(this, visible, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::setVisible(visible);
  }

  //  QSGTransformNode *QQuickItemPrivate::createTransformNode()
  QSGTransformNode *createTransformNode() override {
    if (taken[38]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall38 call = reinterpret_cast<CuteQQuickStackViewPrivateCall38>(taken[38]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QSGTransformNode *>(given);
    }
    return QQuickItemPrivate::createTransformNode();
  }

  //  void QQuickItemPrivate::updatePolish()
  void updatePolish() override {
    if (taken[39]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall39 call = reinterpret_cast<CuteQQuickStackViewPrivateCall39>(taken[39]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::updatePolish();
  }

  //  void QQuickItemPrivate::dumpItemTree(int indent) const
  void dumpItemTree(int indent) const override {
    if (taken[40]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall40 call = reinterpret_cast<CuteQQuickStackViewPrivateCall40>(taken[40]);
      call(this, indent, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::dumpItemTree(indent);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[41]) {
      int handled = 0;
      CuteQQuickStackViewPrivateCall41 call = reinterpret_cast<CuteQQuickStackViewPrivateCall41>(taken[41]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickStackView *QQuickStackViewPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickStackView *ritual_ZN22QQuickStackViewPrivate6q_funcEv(
    QQuickStackViewPrivate *self) {
  return self->q_func();
}

//  const QQuickStackView *QQuickStackViewPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickStackView *ritual_ZNK22QQuickStackViewPrivate6q_funcEv(
    const QQuickStackViewPrivate *self) {
  return self->q_func();
}

//  QQuickStackViewPrivate *QQuickStackViewPrivate::get(QQuickStackView
//      *view)
extern "C" Q_DECL_EXPORT
QQuickStackViewPrivate *ritual_ZN22QQuickStackViewPrivate3getEP15QQuickStackView(
    QQuickStackView *view) {
  return QQuickStackViewPrivate::get(view);
}

//  void QQuickStackViewPrivate::warn(const QString &error)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickStackViewPrivate4warnERK7QString(
    QQuickStackViewPrivate *self,
    const QString *error) {
  self->warn(*error);
}

//  void QQuickStackViewPrivate::warnOfInterruption(const QString
//      &attemptedOperation)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickStackViewPrivate18warnOfInterruptionERK7QString(
    QQuickStackViewPrivate *self,
    const QString *attemptedOperation) {
  self->warnOfInterruption(*attemptedOperation);
}

//  void QQuickStackViewPrivate::setCurrentItem(QQuickStackElement *element)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickStackViewPrivate14setCurrentItemEP18QQuickStackElement(
    QQuickStackViewPrivate *self,
    QQuickStackElement *element) {
  self->setCurrentItem(element);
}

//  QList<QQuickStackElement *>
//      QQuickStackViewPrivate::parseElements(QQmlEngine *engine, const
//      QList<QQuickStackViewArg> &args)
extern "C" Q_DECL_EXPORT
QList<QQuickStackElement *> *ritual_ZN22QQuickStackViewPrivate13parseElementsEP10QQmlEngineRK5QListI18QQuickStackViewArgE(
    QQuickStackViewPrivate *self,
    QQmlEngine *engine,
    const QList<QQuickStackViewArg> *args) {
  return new QList<QQuickStackElement *>(self->parseElements(engine, *args));
}

//  QQuickStackElement *QQuickStackViewPrivate::findElement(QQuickItem *item)
//      const
extern "C" Q_DECL_EXPORT
QQuickStackElement *ritual_ZNK22QQuickStackViewPrivate11findElementEP10QQuickItem(
    const QQuickStackViewPrivate *self,
    QQuickItem *item) {
  return self->findElement(item);
}

//  QQuickStackElement *QQuickStackViewPrivate::findElement(const QV4::Value
//      &value) const
extern "C" Q_DECL_EXPORT
QQuickStackElement *ritual_ZNK22QQuickStackViewPrivate11findElementERKN3QV45ValueE(
    const QQuickStackViewPrivate *self,
    const QV4::Value *value) {
  return self->findElement(*value);
}

//  bool QQuickStackViewPrivate::popElements(QV4::ExecutionEngine *v4,
//      QQuickStackElement *element)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQuickStackViewPrivate11popElementsEPN3QV415ExecutionEngineEP18QQuickStackElement(
    QQuickStackViewPrivate *self,
    QV4::ExecutionEngine *v4,
    QQuickStackElement *element) {
  return self->popElements(v4, element);
}

#if QT_CONFIG(quick_viewtransitions)
//  void QQuickStackViewPrivate::ensureTransitioner()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickStackViewPrivate18ensureTransitionerEv(
    QQuickStackViewPrivate *self) {
  self->ensureTransitioner();
}
#endif  // QT_CONFIG(quick_viewtransitions)

#if QT_CONFIG(quick_viewtransitions)
//  void QQuickStackViewPrivate::viewItemTransitionFinished(QQuickItemViewTra
//      nsitionableItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickStackViewPrivate26viewItemTransitionFinishedEP32QQuickItemViewTransitionableItem(
    QQuickStackViewPrivate *self,
    QQuickItemViewTransitionableItem *item) {
  self->viewItemTransitionFinished(item);
}
#endif  // QT_CONFIG(quick_viewtransitions)

//  void QQuickStackViewPrivate::setBusy(bool busy)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickStackViewPrivate7setBusyEb(
    QQuickStackViewPrivate *self,
    bool busy) {
  self->setBusy(busy);
}

//  void QQuickStackViewPrivate::depthChange(int newDepth, int oldDepth)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickStackViewPrivate11depthChangeEii(
    QQuickStackViewPrivate *self,
    int newDepth,
    int oldDepth) {
  self->depthChange(newDepth, oldDepth);
}

//  QQuickStackViewPrivate as the QQuickItemViewTransitionChangeListener it
//      is built on
extern "C" Q_DECL_EXPORT
QQuickItemViewTransitionChangeListener *ritual_cast_QQuickStackViewPrivate_QQuickItemViewTransitionChangeListener(
    QQuickStackViewPrivate *self) {
  return static_cast<QQuickItemViewTransitionChangeListener *>(self);
}

//  a Python function taken by a CuteQQuickStackViewPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickStackViewPrivate(
    QQuickStackViewPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickStackViewPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/qjsvalue.h>

//  reads the data member bool QQuickStackViewPrivate::busy
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickStackViewPrivate4busy(QQuickStackViewPrivate *self) {
  return self->busy;
}

//  writes the data member bool QQuickStackViewPrivate::busy
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickStackViewPrivate4busy(
    QQuickStackViewPrivate *self,
    bool value) {
  self->busy = value;
}

//  reads the data member bool QQuickStackViewPrivate::modifyingElements
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickStackViewPrivate17modifyingElements(
    QQuickStackViewPrivate *self) {
  return self->modifyingElements;
}

//  writes the data member bool QQuickStackViewPrivate::modifyingElements
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickStackViewPrivate17modifyingElements(
    QQuickStackViewPrivate *self,
    bool value) {
  self->modifyingElements = value;
}

//  reads the data member QString QQuickStackViewPrivate::operation
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QQuickStackViewPrivate9operation(
    QQuickStackViewPrivate *self) {
  return new QString(self->operation);
}

//  writes the data member QString QQuickStackViewPrivate::operation
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickStackViewPrivate9operation(
    QQuickStackViewPrivate *self,
    const QString *value) {
  self->operation = *value;
}

//  reads the data member QJSValue QQuickStackViewPrivate::initialItem
extern "C" Q_DECL_EXPORT
QJSValue *ritual_get_22QQuickStackViewPrivate11initialItem(
    QQuickStackViewPrivate *self) {
  return &self->initialItem;
}

//  writes the data member QJSValue QQuickStackViewPrivate::initialItem
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickStackViewPrivate11initialItem(
    QQuickStackViewPrivate *self,
    const QJSValue *value) {
  self->initialItem = *value;
}

//  reads the data member QQuickItem * QQuickStackViewPrivate::currentItem
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_22QQuickStackViewPrivate11currentItem(
    QQuickStackViewPrivate *self) {
  return self->currentItem;
}

//  writes the data member QQuickItem * QQuickStackViewPrivate::currentItem
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickStackViewPrivate11currentItem(
    QQuickStackViewPrivate *self,
    QQuickItem *value) {
  self->currentItem = value;
}

//  reads the data member QList<QQuickStackElement *>
//      QQuickStackViewPrivate::removed
extern "C" Q_DECL_EXPORT
QList<QQuickStackElement *> *ritual_get_22QQuickStackViewPrivate7removed(
    QQuickStackViewPrivate *self) {
  return &self->removed;
}

//  writes the data member QList<QQuickStackElement *>
//      QQuickStackViewPrivate::removed
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickStackViewPrivate7removed(
    QQuickStackViewPrivate *self,
    const QList<QQuickStackElement *> *value) {
  self->removed = *value;
}

#if QT_CONFIG(quick_viewtransitions)
//  reads the data member QQuickItemViewTransitioner *
//      QQuickStackViewPrivate::transitioner
extern "C" Q_DECL_EXPORT
QQuickItemViewTransitioner *ritual_get_22QQuickStackViewPrivate12transitioner(
    QQuickStackViewPrivate *self) {
  return self->transitioner;
}
#endif  // QT_CONFIG(quick_viewtransitions)

#if QT_CONFIG(quick_viewtransitions)
//  writes the data member QQuickItemViewTransitioner *
//      QQuickStackViewPrivate::transitioner
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickStackViewPrivate12transitioner(
    QQuickStackViewPrivate *self,
    QQuickItemViewTransitioner *value) {
  self->transitioner = value;
}
#endif  // QT_CONFIG(quick_viewtransitions)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(quick_viewtransitions)
//  QQuickStackViewPrivate::QQuickStackViewPrivate()
extern "C" Q_DECL_EXPORT
QQuickStackViewPrivate *ritual_ZN22QQuickStackViewPrivateC1Ev() {
  return new CuteQQuickStackViewPrivate();
}
#endif  // QT_CONFIG(quick_viewtransitions)

#if QT_CONFIG(quick_viewtransitions)
//  void QQuickStackViewPrivate::viewItemTransitionFinished(QQuickItemViewTra
//      nsitionableItem *item)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickStackViewPrivate26viewItemTransitionFinishedEP32QQuickItemViewTransitionableItem(
    QQuickStackViewPrivate *self,
    QQuickItemViewTransitionableItem *item) {
  self->QQuickStackViewPrivate::viewItemTransitionFinished(item);
}
#endif  // QT_CONFIG(quick_viewtransitions)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QQuickStackElement *> QQuickStackViewPrivate::parseElements(int
//      from, QQmlV4FunctionPtr args, QStringList *errors)
extern "C" Q_DECL_EXPORT
QList<QQuickStackElement *> *ritual_ZN22QQuickStackViewPrivate13parseElementsEiP14QQmlV4FunctionP5QListI7QStringE(
    QQuickStackViewPrivate *self,
    int from,
    QQmlV4FunctionPtr args,
    QStringList *errors) {
  return new QList<QQuickStackElement *>(
      self->parseElements(
          from,
          args,
          errors));
}

//  QQuickStackElement *QQuickStackViewPrivate::createElement(const
//      QV4::Value &value, const QQmlRefPointer<QQmlContextData> &context,
//      QString *error)
extern "C" Q_DECL_EXPORT
QQuickStackElement *ritual_ZN22QQuickStackViewPrivate13createElementERKN3QV45ValueERK14QQmlRefPointerI15QQmlContextDataEP7QString(
    QQuickStackViewPrivate *self,
    const QV4::Value *value,
    const QQmlRefPointer<QQmlContextData> *context,
    QString *error) {
  return self->createElement(*value, *context, error);
}

//  bool QQuickStackViewPrivate::pushElements(QV4::ExecutionEngine *v4, const
//      QList<QQuickStackElement *> &elements)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQuickStackViewPrivate12pushElementsEPN3QV415ExecutionEngineERK5QListIP18QQuickStackElementE(
    QQuickStackViewPrivate *self,
    QV4::ExecutionEngine *v4,
    const QList<QQuickStackElement *> *elements) {
  return self->pushElements(v4, *elements);
}

//  bool QQuickStackViewPrivate::pushElement(QV4::ExecutionEngine *v4,
//      QQuickStackElement *element)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQuickStackViewPrivate11pushElementEPN3QV415ExecutionEngineEP18QQuickStackElement(
    QQuickStackViewPrivate *self,
    QV4::ExecutionEngine *v4,
    QQuickStackElement *element) {
  return self->pushElement(v4, element);
}

//  bool QQuickStackViewPrivate::replaceElements(QV4::ExecutionEngine *v4,
//      QQuickStackElement *element, const QList<QQuickStackElement *>
//      &elements)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQuickStackViewPrivate15replaceElementsEPN3QV415ExecutionEngineEP18QQuickStackElementRK5QListIS4_E(
    QQuickStackViewPrivate *self,
    QV4::ExecutionEngine *v4,
    QQuickStackElement *element,
    const QList<QQuickStackElement *> *elements) {
  return self->replaceElements(v4, element, *elements);
}

#if QT_CONFIG(quick_viewtransitions)
//  QQuickItem *QQuickStackViewPrivate::popToItem(QV4::ExecutionEngine *v4,
//      QQuickItem *item, QQuickStackView::Operation operation,
//      CurrentItemPolicy currentItemPolicy)
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZN22QQuickStackViewPrivate9popToItemEPN3QV415ExecutionEngineEP10QQuickItemN15QQuickStackView9OperationENS_17CurrentItemPolicyE(
    QQuickStackViewPrivate *self,
    QV4::ExecutionEngine *v4,
    QQuickItem *item,
    QQuickStackView::Operation operation,
    QQuickStackViewPrivate::CurrentItemPolicy currentItemPolicy) {
  return self->popToItem(v4, item, operation, currentItemPolicy);
}
#endif  // QT_CONFIG(quick_viewtransitions)

#if QT_CONFIG(quick_viewtransitions)
//  void QQuickStackViewPrivate::startTransition(const QQuickStackTransition
//      &first, const QQuickStackTransition &second, bool immediate)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickStackViewPrivate15startTransitionERK21QQuickStackTransitionS2_b(
    QQuickStackViewPrivate *self,
    const QQuickStackTransition *first,
    const QQuickStackTransition *second,
    bool immediate) {
  self->startTransition(*first, *second, immediate);
}
#endif  // QT_CONFIG(quick_viewtransitions)

#if QT_CONFIG(quick_viewtransitions)
//  void QQuickStackViewPrivate::completeTransition(QQuickStackElement
//      *element, QQuickTransition *transition, QQuickStackView::Status
//      status)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickStackViewPrivate18completeTransitionEP18QQuickStackElementP16QQuickTransitionN15QQuickStackView6StatusE(
    QQuickStackViewPrivate *self,
    QQuickStackElement *element,
    QQuickTransition *transition,
    QQuickStackView::Status status) {
  self->completeTransition(element, transition, status);
}
#endif  // QT_CONFIG(quick_viewtransitions)

//  reads the data member QSet<QQuickStackElement *>
//      QQuickStackViewPrivate::removing
extern "C" Q_DECL_EXPORT
QSet<QQuickStackElement *> *ritual_get_22QQuickStackViewPrivate8removing(
    QQuickStackViewPrivate *self) {
  return &self->removing;
}

//  writes the data member QSet<QQuickStackElement *>
//      QQuickStackViewPrivate::removing
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickStackViewPrivate8removing(
    QQuickStackViewPrivate *self,
    const QSet<QQuickStackElement *> *value) {
  self->removing = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickStackViewPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickStackViewPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickStackViewPrivate>());
}
